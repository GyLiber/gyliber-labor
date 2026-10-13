# Release history and stopping checkpoint

Checked 13 October 2026 (Africa/Johannesburg).

| Release | Verified tag commit | Provenance |
| --- | --- | --- |
| [v1.0.0 — Initial Stable Workflow](https://github.com/GyLiber/gyliber-labor/releases/tag/v1.0.0) | `58caf83b27eba8a9ea09b12eb7a8a90af3317a11` | Historical release commit dated 30 August 2026; release/tag published retrospectively 13 October 2026. |
| [v1.1.0 — Low-Friction Daily Execution](https://github.com/GyLiber/gyliber-labor/releases/tag/v1.1.0) | `f7b03ac8bba155554490369648fb688863422189` | PR #1 implementation; version in `pyproject.toml` is 1.1.0, with tests in GitHub Actions on Python 3.10/3.12. |

Both tags are lightweight refs to commits, not annotated/signed attestations. They are distinct from the subsequent documentation-only closeout commit. The temporary historical `release-anchor/v1.0.0` branch was created solely so GitHub's release UI could select the old commit. The published v1.0.0 tag remains valid independently of that branch; do not rewrite or move it.

## Resume operational usage

1. In the project checkout, run `gyliber today` (read-only). The current `data/active` fixtures may contain unfinished August 2026 work; do not silently delete or mark it complete.
2. Select a genuine imminent mathematical obligation from Command Center Resolution Control. Prepare a small decomposition, run `gyliber prepare decomposition/<file>.json`, and `gyliber activate` only after checking active IDs for conflicts.
3. Run `gyliber` to work one output at a time. Produce and independently check the real artifact before pressing `D`. `N` only changes focus; `Q` exits without completion.
4. Treat Command Center commitment/readiness and Labor atomic-output completion as distinct reports. No automatic synchronization currently exists.

## Future work (not part of v1.1.0)

- Make stale work explicit without inventing completion or overwriting history.
- Introduce tested date-only and timezone semantics for deadlines.
- Minimize session preparation overhead from observed use rather than speculative infrastructure.
- Improve durable evidence linking for completion, preserving independent mathematical verification.

**Stop:** release tags, code and automated tests remain unchanged. No feature, hosting or data migration should occur as part of this documentation update.
