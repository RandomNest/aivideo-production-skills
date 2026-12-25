# AI Video Production Skills · V2

A filmmaking workflow for writers, directors, editors and the agents working with them. Start with a creative question. Carry the answer through the shot plan, the soundtrack and a cut you can reopen.

This is the film agency of Artificial Human Films, shared so anyone can use it. It works for any film. All examples are invented.

**Try the nine-second scene.** An apprentice expects the polish tin. Her boss hands her the shop key. If the bell rings before she looks up, the sound gives away the promotion. The [Opening Hours rehearsal](examples/demo_short_film/README.md) lets you break the edit and see exactly which check catches it.

```sh
python3 studio.py check examples/demo_short_film
python3 studio.py budget examples/demo_short_film/budget.json
python3 -m unittest discover -s tests -v
```

Python 3.9 or later, standard library only. No account, GPU or media required. The sample intentionally includes one rejected take and a pending creative review.

## Choose a starting point

| What you have | Where to start | What you leave with |
| --- | --- | --- |
| A premise, conflicting pitches or pages | [Development](docs/how_to_run.md#development) | A decision, revised pages and the facts each character enters with |
| One difficult moment | [Scene test](docs/how_to_run.md#scene-test) | A bounded experiment, timed boards and a cut to screen |
| Approved material | [Production](docs/how_to_run.md#production) | Traceable takes, reviewed sequence, delivery and recovery record |

Read the [run guide](docs/how_to_run.md) before using a workflow. The [department index](docs/overview.md) links all 34 skills. Open only the assignments you need. You can work manually, point a coding agent at this checkout or copy selected skill directories to your host’s skills location. Keep the shared guides accessible.

> Example assignment — Use the writers’ room and screenplay skills. Give the apprentice two different reasons to hesitate. Protect the silent handoff. Save a proposed revision and tell the editor which sound cue would change.

## What runs

The local checker creates starter files, replays reviewed changes, checks selected take ranges, scores supplied observations, tests cue order, verifies selected production file hashes and calculates resource limits. It reads declarations. People still judge performances, inspect media, approve rights, reserve resources, run jobs and sign off on the cut. There is no automatic queue submission or spend.

- [Architecture and authority](docs/ARCHITECTURE.md) · [Agent contract](docs/agent_contract.md) · [Revision paths](docs/loop_architecture.md)
- [File formats](docs/data_spine_templates.md) · [Naming](docs/artifact_naming.md) · [Model selection](docs/model_policy.md) · [Budgets](docs/budget_policy.md)
- [Upgrade from V1](VERSIONS.md) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)
