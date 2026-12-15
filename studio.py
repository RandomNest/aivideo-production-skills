"""Local, read-only checks except for explicit project initialization. Python 3.9+."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

SHOTS = ("shot_id,scene_id,duration_s,camera_type,blocking_summary,set_id,char_ids,"
         "hero_tier,complexity_level,regen_risk_estimate,notes").split(",")
CATEGORIES = {"face", "wardrobe", "set", "props", "light", "motion", "audio"}
MINIMUM = {"A": 90, "B": 80, "C": 70}
LIMIT = {"A": 3, "B": 2, "C": 2}
MODES = ("development", "test", "production")


def require(condition, why):
    if not condition:
        raise ValueError(why)


def natural(n, label, minimum=0):
    require(type(n) is int and n >= minimum, f"{label} must be an integer >= {minimum}")
    return n


def filled(s):
    return isinstance(s, str) and bool(s.strip())


def unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, f"duplicate key {k}")
        result[k] = v
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def budget(job):
    """Evaluate the proposed next attempt before any reservation or dispatch."""
    tier = job["tier"]
    require(tier in LIMIT, "unknown tier")
    attempts = natural(job["attempts_used"], "attempts_used")
    limit = natural(job.get("limit", LIMIT[tier]), "limit", 1)
    stops = ["attempt limit"] if attempts >= limit else []
    warnings = []
    totals = {}
    require(isinstance(job["resources"], dict) and job["resources"],
            "declare at least one capped resource")
    for name, row in job["resources"].items():
        require(filled(name), "resource name is empty")
        cap = natural(row["cap"], name, 1)
        total = sum(natural(row[k], name) for k in ("spent", "reserved", "next"))
        totals[name] = total
        if total >= cap:
            stops.append(name)
        elif 10 * total >= 9 * cap:
            warnings.append(name)
    return {"decision": "STOP" if stops else "WARN" if warnings else "PASS",
            "blocked": stops, "review": warnings, "projected": totals}


def replay(opening, changes):
    """Complete before/after values for existing, flat fact IDs. No input mutations."""
    require(isinstance(opening["facts"], dict) and isinstance(changes, list), "invalid state format")
    facts = dict(opening["facts"])
    version = natural(opening["version"], "opening version", 1)
    require(facts and all(filled(k) and filled(v) for k, v in facts.items()), "empty fact")
    seen = set()
    history = {version: facts}
    for item in changes:
        key = item["id"]
        require(filled(key) and key not in seen, "duplicate or missing change ID")
        seen.add(key)
        require(re.fullmatch(r"S[0-9]{2,}", item["scene"]) and filled(item["revision"]),
                "missing scene or revision")
        require(natural(item["base"], "base") == version, f"{key} stale base")
        require(item["review"] in ("PASS", "FAIL") and filled(item["reason"]), "unreviewed change")
        candidate = facts.copy()
        require(item["set"], "empty change")
        for fact, pair in item["set"].items():
            require(isinstance(pair, list) and len(pair) == 2, "expected [before, after]")
            before, after = pair
            require(fact in facts and before == facts[fact] and filled(after)
                    and before != after, f"{key} invalid change to {fact}")
            candidate[fact] = after
        if item["review"] == "PASS":
            version += 1
            facts = candidate
            history[version] = facts
    return history


def grade(tier, take):
    scores = take["scores"]
    require(isinstance(scores, dict), "scores must be an object")
    require(scores and set(scores) <= CATEGORIES, "invalid QC categories")
    require(all(type(n) is int and 0 <= n <= 2 for n in scores.values()), "invalid QC score")
    require(type(take["critical"]) is bool, "critical must be boolean")
    if set(scores) != CATEGORIES:
        require(filled(take.get("omitted_reason")), "explain omitted categories")
    if take["critical"] or 0 in scores.values():
        return "FAIL"
    if sum(scores.values()) * 100 < 2 * len(scores) * MINIMUM[tier]:
        return "FIX"
    return "PASS"


def read_shots(path):
    shots = {}
    with path.open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream)
        require(rows.fieldnames == SHOTS, "shot list column order")
        for row in rows:
            require(None not in row and None not in row.values()
                    and all(filled(row[k]) for k in SHOTS if k != "notes"),
                    "malformed shot row")
            sid = row["shot_id"]
            require(re.fullmatch(r"S[0-9]{2,}_SH[0-9]{2,}", sid)
                    and sid.split("_")[0] == row["scene_id"] and sid not in shots,
                    f"invalid or repeated shot {sid}")
            require(row["hero_tier"] in MINIMUM and 0 < float(row["duration_s"]) < float("inf"),
                    f"invalid tier or duration {sid}")
            require(all(row[k] in ("low", "medium", "high")
                        for k in ("complexity_level", "regen_risk_estimate")), "invalid risk")
            shots[sid] = row
    require(shots, "no shots")
    return shots


def verify_file(folder, ref):
    relative = Path(ref["path"])
    path = (folder / relative).resolve()
    require(not relative.is_absolute() and folder.resolve() in path.parents
            and path.is_file(), "source must be inside project")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    require(digest.hexdigest() == ref["sha256"], f"changed source {relative}")


def check(folder):
    project = load(folder / "project.json")
    mode = project["mode"]
    require(mode in MODES and filled(project["question"]), "mode and creative question required")
    history = replay(project["opening"], project["changes"])
    summary = {"mode": mode, "state_version": max(history), "facts": history[max(history)]}
    if mode == "development":
        return summary
    shots = read_shots(folder / "shots.csv")
    expected = project["shot_states"]
    require(isinstance(expected, dict) and set(expected) == set(shots)
            and all(type(v) is int and v in history for v in expected.values()),
            "bind every shot to a valid state")
    takes = {}
    require(isinstance(project["takes"], list), "invalid takes")
    for take in project["takes"]:
        tid = take["id"]
        sid = take["shot"]
        require(filled(tid) and tid not in takes and sid in shots, "duplicate take or unknown shot")
        natural(take["frames"], "frames", 1)
        state = history[natural(take["state"], "state", 1)]
        require(take["observed"], "record visible facts")
        mismatch = (take["state"] != expected[sid] or
                    any(k not in state or state[k] != v for k, v in take["observed"].items()))
        result = grade(shots[sid]["hero_tier"], take)
        takes[tid] = "FAIL" if mismatch else result
    edit = project["edit"]
    natural(edit["fps"], "fps", 1)
    length = 0
    by_id = {t["id"]: t for t in project["takes"]}
    for clip in edit["clips"]:
        tid = clip["take"]
        require(takes[tid] == "PASS", f"unusable take {tid}")
        take = by_id[tid]
        start = natural(clip["in"], "in")
        end = natural(clip["out"], "out")
        require(start < end <= take["frames"], "clip outside source")
        length += end - start
        if mode == "production":
            require(take["cleared"] is True and take["proxy_pass"] is True,
                    "clearance and proxy signoff required")
            for field in ("source", "manifest"):
                verify_file(folder, take[field])
    require(length and isinstance(edit["cues"], dict) and edit["cues"]
            and isinstance(edit["before"], list) and edit["before"], "empty cut or missing cue test")
    for frame in edit["cues"].values():
        require(natural(frame, "cue") < length, "cue outside cut")
    for pair in edit["before"]:
        require(isinstance(pair, list) and len(pair) == 2, "expected two cue IDs")
        first, second = pair
        require(edit["cues"][first] < edit["cues"][second], f"{first} must precede {second}")
    require(edit["review"] in ("PENDING", "PASS", "FAIL"), "unknown cut review")
    require(edit["review"] != "FAIL", "cut returned to editorial")
    if mode == "production":
        require(edit["review"] == "PASS" and filled(edit["approver"])
                and edit["relinked"] is True, "signoff and relink required")
    summary.update(shots=len(shots), verdicts=takes, cut_frames=length, review=edit["review"])
    return summary


def init(folder):
    folder.mkdir(parents=True, exist_ok=False)
    data = {"mode": "development", "question": "", "opening": {"version": 1, "facts": {}},
            "changes": [], "shot_states": {}, "takes": [],
            "edit": {"fps": 24, "clips": [], "cues": {},
                     "before": [], "review": "PENDING"}}
    (folder / "project.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (folder / "shots.csv").write_text(",".join(SHOTS) + "\n", encoding="utf-8")
    return {"created": str(folder), "next": "Fill in question and opening facts."}


def workflow(path, catalog):
    """Inspect saved ComfyUI API data locally. Never execute the graph."""
    data = load(path)
    graph = data.get("prompt", data)
    nodes = load(catalog)
    require(isinstance(graph, dict) and graph and isinstance(nodes, dict) and nodes,
            "expected a nonempty API workflow and node catalog")
    required = set()
    for key, node in graph.items():
        require(isinstance(node, dict) and filled(node.get("class_type"))
                and isinstance(node.get("inputs"), dict), f"invalid API node {key}")
        required.add(node["class_type"])
    missing = sorted(required - nodes.keys())
    require(not missing, f"missing node classes: {missing}")
    return {"workflow_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "classes_found": sorted(required),
            "remaining": "Verify weights, settings, memory, permissions and a permitted proxy."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("init", "check", "budget", "workflow"))
    parser.add_argument("path", type=Path)
    parser.add_argument("catalog", nargs="?", type=Path)
    args = parser.parse_args()
    if (args.command == "workflow") != bool(args.catalog):
        parser.error("provide a node catalog only for workflow")
    try:
        if args.command == "init":
            result = init(args.path)
        elif args.command == "workflow":
            result = workflow(args.path, args.catalog)
        elif args.command == "budget":
            result = budget(load(args.path))
        else:
            result = check(args.path)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, csv.Error, OverflowError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return {"WARN": 2, "STOP": 3}.get(result.get("decision"), 0)


if __name__ == "__main__":
    sys.exit(main())
