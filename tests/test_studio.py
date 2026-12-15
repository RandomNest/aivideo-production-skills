import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import studio


ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples/demo_short_film"


class ProjectTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "copy"
        shutil.copytree(DEMO, self.folder)
        self.project = studio.load(self.folder / "project.json")

    def check(self):
        (self.folder / "project.json").write_text(json.dumps(self.project), encoding="utf-8")
        return studio.check(self.folder)

    def test_demo(self):
        result = self.check()
        self.assertEqual(result["state_version"], 2)
        self.assertEqual(result["facts"]["door"], "locked")
        self.assertEqual(result["facts"]["key.holder"], "Rae")
        self.assertEqual(result["verdicts"], {"wide": "PASS", "wrong": "FAIL", "look": "PASS"})
        self.assertEqual(result["cut_frames"], 216)
        self.assertEqual(result["review"], "PENDING")

    def test_initialize_once(self):
        dest = self.folder / "new"
        studio.init(dest)
        with self.assertRaises(FileExistsError):
            studio.init(dest)
        with self.assertRaises(ValueError):
            studio.check(dest)
        p = studio.load(dest / "project.json")
        p["question"] = "Who leaves?"
        p["opening"]["facts"] = {"bus": "waiting"}
        (dest / "project.json").write_text(json.dumps(p))
        self.assertEqual(studio.check(dest)["state_version"], 1)

    def test_rejected_candidate_does_not_mutate_opening(self):
        opening = self.project["opening"]
        history = studio.replay(opening, self.project["changes"])
        self.assertEqual(history[1], opening["facts"])
        self.assertEqual(opening["facts"]["key.holder"], "Inez")
        self.assertNotEqual(history[1], history[2])

    def test_stale_base(self):
        self.project["changes"][1]["base"] = 2
        with self.assertRaisesRegex(ValueError, "stale"):
            self.check()

    def test_duplicate(self):
        self.project["changes"].append(self.project["changes"][0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.check()

    def test_wrong_previous_value(self):
        self.project["changes"][1]["set"]["door"] = ["open", "closed"]
        with self.assertRaisesRegex(ValueError, "invalid change"):
            self.check()

    def test_wrong_moment_even_when_facts_match_it(self):
        take = self.project["takes"][0]
        take.update(state=2, observed={"key.holder": "Rae"})
        with self.assertRaisesRegex(ValueError, "unusable"):
            self.check()

    def test_rejected_take_selected(self):
        self.project["edit"]["clips"][1]["take"] = "wrong"
        with self.assertRaisesRegex(ValueError, "unusable"):
            self.check()

    def test_early_audio_with_passing_pictures(self):
        self.project["edit"]["cues"]["bell"] = 120
        with self.assertRaisesRegex(ValueError, "look must precede bell"):
            self.check()

    def test_out_of_range(self):
        self.project["edit"]["clips"][0]["out"] = 121
        with self.assertRaisesRegex(ValueError, "outside source"):
            self.check()

    def test_invalid_header(self):
        p = self.folder / "shots.csv"
        p.write_text(p.read_text().replace("shot_id", "id"))
        with self.assertRaisesRegex(ValueError, "column order"):
            self.check()

    def test_duplicate_shot(self):
        p = self.folder / "shots.csv"
        p.write_text(p.read_text().replace("S01_SH02", "S01_SH01"))
        with self.assertRaisesRegex(ValueError, "repeated shot"):
            self.check()

    def test_production_release(self):
        self.project["mode"] = "production"
        with self.assertRaises((KeyError, ValueError)):
            self.check()
        for take in self.project["takes"]:
            if take["id"] == "wrong":
                continue
            take.update(cleared=True, proxy_pass=True)
            for key in ("source", "manifest"):
                path = self.folder / (take["id"] + "-" + key)
                path.write_bytes(b"test")
                take[key] = {"path": path.name, "sha256": hashlib.sha256(b"test").hexdigest()}
        with self.assertRaisesRegex(ValueError, "signoff"):
            self.check()
        self.project["edit"].update(review="PASS", approver="Editor", relinked=True)
        self.assertEqual(self.check()["review"], "PASS")
        path.write_bytes(b"modified")
        with self.assertRaisesRegex(ValueError, "changed source"):
            self.check()

    def test_cli_budget_codes(self):
        path = self.folder / "budget.json"
        job = studio.load(path)
        for value, expected in [(120, 0), (200, 2), (300, 3), (-1, 1)]:
            job["resources"]["project_cents"]["next"] = value
            path.write_text(json.dumps(job))
            result = subprocess.run([sys.executable, str(ROOT / "studio.py"), "budget", str(path)],
                                    capture_output=True)
            self.assertEqual(result.returncode, expected, result.stderr)

    def test_missing_source(self):
        with self.assertRaisesRegex(ValueError, "inside project"):
            studio.verify_file(self.folder, {"path": "missing.mov"})

    def test_csv_short_row(self):
        path = self.folder / "shots.csv"
        rows = path.read_text().splitlines()
        rows[1] = rows[1].rsplit(",", 1)[0]
        path.write_text("\n".join(rows) + "\n")
        with self.assertRaisesRegex(ValueError, "malformed shot"):
            self.check()

    def test_workflow_catalog(self):
        graph = self.folder / "graph.json"
        catalog = self.folder / "catalog.json"
        graph.write_text('{"1":{"class_type":"Example","inputs":{}}}')
        catalog.write_text('{"Other":{}}')
        with self.assertRaisesRegex(ValueError, "missing node"):
            studio.workflow(graph, catalog)
        catalog.write_text('{"Example":{}}')
        self.assertEqual(studio.workflow(graph, catalog)["classes_found"], ["Example"])


class PolicyTests(unittest.TestCase):
    def test_thresholds(self):
        job = studio.load(DEMO / "budget.json")
        for total, outcome in [(89, "PASS"), (90, "WARN"), (99, "WARN"),
                               (100, "STOP"), (101, "STOP")]:
            with self.subTest(total=total):
                job["resources"]["project_cents"]["next"] = total * 10 - 700
                self.assertEqual(studio.budget(job)["decision"], outcome)

    def test_attempt_limit(self):
        job = studio.load(DEMO / "budget.json")
        for tier, count in [("A", 3), ("B", 2), ("C", 2)]:
            job.update(tier=tier, attempts_used=count - 1)
            self.assertEqual(studio.budget(job)["decision"], "PASS")
            job["attempts_used"] = count
            self.assertEqual(studio.budget(job)["decision"], "STOP")

    def test_multiple_resources(self):
        job = studio.load(DEMO / "budget.json")
        job["resources"]["gpu_seconds"]["next"] = 310
        self.assertEqual(studio.budget(job)["blocked"], ["gpu_seconds"])

    def test_bad_price(self):
        job = studio.load(DEMO / "budget.json")
        for price in (-1, False, "10", None):
            job["resources"]["gpu_seconds"]["next"] = price
            with self.assertRaises(ValueError):
                studio.budget(job)

    def test_normalized_scores_and_veto(self):
        take = studio.load(DEMO / "project.json")["takes"][2]
        take["scores"]["light"] = 1
        self.assertEqual(studio.grade("A", take), "PASS")
        take["scores"]["audio"] = 2
        self.assertEqual(studio.grade("A", take), "PASS")
        take["scores"]["motion"] = 1
        self.assertEqual(studio.grade("A", take), "FIX")
        take["scores"]["light"] = 0
        self.assertEqual(studio.grade("C", take), "FAIL")
        take["scores"]["light"] = 2
        take["critical"] = True
        self.assertEqual(studio.grade("C", take), "FAIL")

    def test_missing_reason(self):
        take = {"critical": False, "scores": {"face": 2}}
        with self.assertRaisesRegex(ValueError, "omitted"):
            studio.grade("A", take)


class RepositoryTests(unittest.TestCase):
    def test_skills(self):
        index = (ROOT / "docs/overview.md").read_text(encoding="utf-8")
        files = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(files), 34)
        for path in files:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                prefix, header, body = text.split("---\n", 2)
                self.assertEqual(prefix, "")
                self.assertIn(f"name: {path.parent.name}\n", header)
                self.assertRegex(path.parent.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertEqual(re.findall(r"^([^ \n:]+):", header, re.M),
                                 ["name", "description", "metadata"])
                self.assertRegex(header, r"(?m)^description: .+")
                for label in ("Required Inputs", "Required Artifacts", "Gate Behavior",
                              "Escalation Policy", "Related Skills"):
                    self.assertIn("# " + label, body)
                self.assertIn(f"../skills/{path.parent.name}/SKILL.md", index)

    def test_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for href in re.findall(r"\]\(([^ )]+)\)", path.read_text(encoding="utf-8")):
                if not href.startswith(("http", "#")):
                    self.assertTrue((path.parent / href.split("#")[0]).is_file(), (path, href))
