# Choosing tools and render workflows

Separate reasoning capability, input modality, shot importance and price. A visual inspector may be inexpensive. A hero close-up may need a better performance direction instead of more computation.

| Need | First choice | Evidence for changing |
| --- | --- | --- |
| Extract or format | Throughput tool with deterministic checks | Repeated schema errors |
| Interpret a choice | Judgment pass | Unresolved conflict between valid readings |
| Resolve a dispute | Specialist or independent review | Evidence outside the current reviewer’s competence |
| Verify a real detail | Research with dates and sources | Disputed claim or missing domain review |
| Inspect space, motion or audio | Tool or person able to inspect that modality | Unresolved temporal, spatial or listening issue |

Keep a dated private profile for each available workflow. Include input and reference support, allowed processing location, rights scope, maximum duration, dimensions, frame rate, masks, start and end frames, audio, version identifiers, measured costs, test evidence and known failures. Reject a missing essential control before comparing price. Re-test after a model or workflow change.

Hero tier describes the shot’s importance. Use A for critical identity or story moments, B for supporting interaction and C for coverage. A permits premium rendering only after a lower-cost failure, diagnosis, cost review and documented authorization within quota. Prefer a staging fix or a composite when the engine cannot represent the action.

## Local ComfyUI handoff

Keep the editable graph and API export. Use `python3 studio.py workflow GRAPH.json NODES.json` with a saved API graph and a saved node catalog from `/object_info`. The offline check compares declared node classes only. Separately verify models, adapters, custom node versions, dynamic inputs, memory and rights on the intended machine. See the [server routes](https://docs.comfy.org/development/comfyui-server/comms_routes).

Save the exact workflow hash, input IDs, settings and output hash in each take manifest. Record the returned job ID and reconcile its history before considering a retry. Preserve the original pixels. Repeating a seed on a different machine may yield different frames.
