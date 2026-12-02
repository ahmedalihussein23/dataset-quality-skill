# Privacy-conscious CSV integrity profile for ML and research

Exploratory analysis can be distorted by missing cells, duplicate rows, constant columns, or malformed CSV structure. This skill summarizes these properties locally without emitting sample records.

Maintained by Ahmed Ali Hussein Al-Janabi. This individual project is a small, inspectable prototype and does not claim production certification.

## Features

- Report schema, missing-cell count, repeated rows, constant columns, and numeric ranges.
- Reject duplicate headers and ragged rows.
- Bound scans with a row cap and report truncation.
- Avoid printing raw sample values; column names and aggregates can still be sensitive.

## Demo

This is a command-line source tool, so the example output is generated locally rather than represented by a hosted screenshot. Use a small authorized fixture first.

## Installation

### Universal Agent Skills CLI

Install into a project with the current Agent Skills CLI (Python is needed only for the bundled script):

```bash
npx skills add ahmedalihussein23/dataset-quality-skill --skill dataset-quality --agent codex --copy --yes
```

The CLI supports repository sources and named skills. See [CLI documentation](https://www.skills.sh/docs/cli). Installation verification is recorded in `TESTING.md`; a test using `DISABLE_TELEMETRY=1` avoids generating leaderboard telemetry.

### Claude Code

The CLI can target Claude Code with `--agent claude-code`. For manual project installation, copy the entire `skills/dataset-quality/` directory to `.claude/skills/dataset-quality/` (user scope: `~/.claude/skills/dataset-quality/`). Keep `scripts/` beside `SKILL.md`.

### OpenAI Codex

The CLI can target Codex with `--agent codex`. For manual project installation, copy the full `skills/dataset-quality/` directory to `.agents/skills/dataset-quality/` (user scope: `~/.agents/skills/dataset-quality/`). Start a new Codex session after adding it.

### GitHub Copilot and other clients

The folder follows the portable Agent Skills layout. The skills CLI documents targets for multiple coding agents, but this project's runtime behavior has not been tested in each client. See the [Agent Skills format](https://agentskills.io/specification) and the [CLI's supported agent list](https://www.skills.sh/docs/cli).

### ChatGPT

This repository does not claim direct raw-`SKILL.md` import into ChatGPT. Use a ChatGPT skill/plugin import surface only if it is available to your account or workspace; no ChatGPT import test has been performed.

## Quick start

```bash
python skills/dataset-quality/scripts/profile_csv.py examples/sample.csv --format markdown
```

## Usage

```bash
python skills/dataset-quality/scripts/profile_csv.py examples/sample.csv --format markdown
```

See [`skills/dataset-quality/SKILL.md`](skills/dataset-quality/SKILL.md) for trigger conditions, workflow, edge cases, and limitations.

## Comparison

This package focuses on local CSV structure and aggregate integrity signals. It is not a general dataframe profiler, schema registry, leakage detector, or privacy scanner. Its deliberate scope keeps the output small and avoids row samples; no competing profiler was benchmarked.

## Supported platforms

| Surface | Status |
|---|---|
| Agent Skills CLI discovery/install | Public GitHub-source install tested with the Agent Skills CLI for Codex; target runtime not tested; see `TESTING.md` |
| Claude Code | Portable skill directory; runtime not tested |
| OpenAI Codex | CLI local install tested; runtime not tested |
| GitHub Copilot | Portable skill directory; runtime not tested |
| ChatGPT | Direct import not claimed or tested |

## Testing

Run the local unit tests, metadata validator, and release preflight example; review `SECURITY.md` before use:

```bash
python -m unittest discover -s tests -v
python scripts/validate_skill.py
```

Test outcomes and CLI installation checks are recorded in [`TESTING.md`](TESTING.md).

## Limitations

- Output is a review aid and may be incomplete or heuristic.
- Do not pass private data unless its local inspection is authorized.
- No browser behavior, client runtime, or cross-platform installation is claimed unless explicitly recorded as tested.

## License and attribution

MIT License. The first version was extracted from the maintainer's [`engineering-agent-skills`](https://github.com/ahmedalihussein23/engineering-agent-skills) collection and is maintained as a separate product. No competitor content or code was copied.

## Contributing

Contributions should include a focused example, tests for executable behavior, clear limits, and no private data or credentials.

