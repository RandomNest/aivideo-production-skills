# Contributing

Start with a filmmaking problem and a small reproducible example. Explain the observed failure, the proposed change and the behavior another operator should see. Use original, shareable material only.

For a skill copy [the template](skills/_TEMPLATE/SKILL_TEMPLATE.md) to `skills/<name>/SKILL.md`. Use a lowercase hyphenated directory matching the name, a routing description and string metadata. Keep invocation details within metadata or the body. Include inputs, outputs, method, acceptance, escalation and handoff. Update the [index](docs/overview.md) and run guide.

Run `python3 -m unittest discover -s tests -v` from the repository root and the two README examples. Include a passing and a failing case for new checks. Mark changes to file formats and provide a migration note. Do not commit credentials, real production references or licensing records.
