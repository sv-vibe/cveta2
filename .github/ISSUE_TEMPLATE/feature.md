---
name: Feature task
about: Define a cveta2 feature and its acceptance criteria.
labels: enhancement
---

<!-- Skills: /to-tickets for the issue brief and dependencies, /triage for incoming requests, /implement for delivery, /pr for the pull request. Repository tracker conventions: docs/agents/issue-tracker.md. -->

## Position in a multi-issue workflow

<!-- Child: use the handoff fields. Parent: use the diagram. Standalone: omit this section. -->

- **Parent** — [#issue]
- **Blocked by** — [#issue and the prerequisite it supplies]
- **Delivers** — [command, artifact, or decision]
- **Blocks** — [#issue consuming the deliverable]
- **Verify the handoff** — [acceptance criterion and replay command or fixture]

```mermaid
flowchart LR
    A["#A · shared prerequisite"] --> B["#B · first deliverable"]
    A --> C["#C · independent deliverable"]
    B --> D["#D · verify combined workflow"]
    C --> D
```

## Feature

[CVAT, dataset, CLI, or Python workflow affected and the change needed.]

**Baseline** — [revision, invocation, observed result]

**Decision** — [affected ADR and rationale, if the feature changes a recorded rule]

## Acceptance criteria

- [ ] Given [input or stored state], [command or public call] produces [observable result].
- [ ] [Feature-specific failure, recovery, or compatibility outcome, if applicable.]

**Review focus** — [fixture or assertion that exposes a plausible implementation mistake]

### Checks

- [ ] `prek run --stage pre-push --all-files`
- [ ] If the feature touches CVAT, S3 or ClearML behavior: `uv run --locked task integration` — the preflight exits 0 available, 3 unavailable, 1 error.

**Implementing agent** — After implementation and linting, post a comment on this GitHub issue with a **Linter exclusions** table. Use the columns **Linter**, **Rule or check**, **Location and affected scope**, **Suppression or setting**, and **Reason**. Include one row per exclusion added or changed by this work, including inline suppressions, configuration entries, and command-line overrides. If none were added or changed, comment “Linter exclusions: none.”
