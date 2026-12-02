# Test and installation record

## Local test

- Product: `dataset-quality`
- Version: `0.1.0`
- Baseline suite: passed locally (one focused unittest test per product). Metadata check: passed locally.

## Agent Skills CLI installation

- Local-source command: `DISABLE_TELEMETRY=1 npx skills add <local-repository-path> --skill dataset-quality --agent codex --copy --yes`
- Status: PASS. The current skills CLI (1.10.0) found one skill and copied the skill file and bundled script into a temporary Codex project.
- Telemetry: disabled during all installation checks; no install counts were generated intentionally.
- Public GitHub-source command: pending independent repository creation.
- Runtime execution inside Codex: not tested by installation alone.

## Additional quality gate

- Release preflight on the complete staged repository: PASS. The tool explicitly reports `security_certified: false`; this check is not certification.
