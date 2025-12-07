# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: `uv`, `pytest`, `FastAPI`, `SQLModel`, `Next.js`
**Storage**: In-Memory (Phase I), Neon Serverless PostgreSQL (Phase II+)
**Testing**: `pytest`
**Target Platform**: CLI (Phase I), Cloud-Native (Phase V)
**Project Type**: Monorepo (`/src` -> `/backend`, `/frontend`)
**Performance Goals**: Fast and simple for Phase I
**Constraints**: Adherence to phased development.
**Scale/Scope**: Console App (Phase I) -> Cloud-Native System (Phase V)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [ ] **Evolutionary Architecture**: Does this feature align with the current project phase?
- [ ] **Business First**: Is this feature delivering immediate user value? Is it simple and not over-engineered?
- [ ] **No "Magic Code"**: Is all new code explicit, typed, and documented?
- [ ] **Monorepo Structure**: Does the file structure align with the project's phased approach?
- [ ] **Type Hints**: Are all new Python functions and methods fully type-hinted?
- [ ] **Docstrings**: Do all new public classes, functions, and methods have clear docstrings?
- [ ] **TDD**: Were tests written first for this feature?
- [ ] **Clean Code**: Does the code separate data models from logic?

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
