---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are MANDATORY per ConstructIQ Constitution (Principle: Test-First Development). All tests MUST be written first and approved before implementation begins.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. Each phase includes quality gates (testing, linting, performance validation).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!-- 
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.
  
  The /speckit.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/
  
  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  
  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure; establish quality gates

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize [language] project with [framework] dependencies
- [ ] T003 [P] Configure linting and formatting tools (eslint/pylint, formatter)
- [ ] T004 [P] Setup test framework and directory structure (unit, integration, e2e, performance)
- [ ] T005 [P] Configure CI/CD to enforce linting, type checking, and test gates
- [ ] T006 [P] Setup logging and observability infrastructure (structured logging, metrics framework)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T007 Setup database schema and migrations framework
- [ ] T008 [P] Implement authentication/authorization framework
- [ ] T009 [P] Setup API routing and middleware structure
- [ ] T010 Create base models/entities that all stories depend on
- [ ] T011 Configure error handling and logging infrastructure (structured errors with user-friendly messages)
- [ ] T012 Setup environment configuration management
- [ ] T013 [P] Create module contracts/interfaces for FPDL parser, layout engine, renderer (per Principle II)
- [ ] T014 [P] Write unit tests for base models and contract compliance

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 1 (MANDATORY per Constitution) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation (Red phase)**

- [ ] T015 [P] [US1] Write unit tests for [component] in tests/unit/test_[name].py (≥85% coverage target)
- [ ] T016 [P] [US1] Write contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T017 [P] [US1] Write integration test for [user journey] in tests/integration/test_[name].py
- [ ] T018 [US1] Get tests approved by stakeholder before implementation

### Implementation for User Story 1 (Green phase)

- [ ] T019 [P] [US1] Create [Entity1] model in src/models/[entity1].py (type hints required)
- [ ] T020 [P] [US1] Create [Entity2] model in src/models/[entity2].py (type hints required)
- [ ] T021 [US1] Implement [Service] in src/services/[service].py (depends on T019, T020)
- [ ] T022 [US1] Implement [endpoint/feature] in src/[location]/[file].py
- [ ] T023 [US1] Add validation and error handling (user-friendly error messages per Principle V)
- [ ] T024 [US1] Add logging and observability (structured logs per Principle VI)
- [ ] T025 [US1] Verify all unit tests pass; achieve coverage target

### Refactor & Quality (Refactor phase)

- [ ] T026 [US1] Code review for principles compliance (modularity, type safety, documentation)
- [ ] T027 [P] [US1] Run linter and type checker; fix all issues
- [ ] T028 [US1] Performance benchmark [operation] against targets; document results
- [ ] T029 [US1] Verify accessibility requirements (keyboard nav, WCAG 2.1 AA if UI component)

**Checkpoint**: User Story 1 complete, tested, and meets all quality gates

---

## Phase 4: User Story 2 - [Title] (Priority: P2)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 2 (MANDATORY per Constitution) ⚠️

- [ ] T030 [P] [US2] Write unit tests for [component] in tests/unit/test_[name].py (≥85% coverage target)
- [ ] T031 [P] [US2] Write contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T032 [P] [US2] Write integration test for [user journey] in tests/integration/test_[name].py

### Implementation for User Story 2

- [ ] T033 [P] [US2] Create [Entity] model in src/models/[entity].py (type hints required)
- [ ] T034 [US2] Implement [Service] in src/services/[service].py
- [ ] T035 [US2] Implement [endpoint/feature] in src/[location]/[file].py
- [ ] T036 [US2] Add validation and error handling
- [ ] T037 [US2] Add logging and observability
- [ ] T038 [US2] Integrate with User Story 1 components (if needed)

### Refactor & Quality (User Story 2)

- [ ] T039 [US2] Code review for principles compliance
- [ ] T040 [P] [US2] Run linter and type checker
- [ ] T041 [US2] Performance benchmark against targets

**Checkpoint**: User Stories 1 AND 2 are both complete and independently functional

---

## Phase 5: User Story 3 - [Title] (Priority: P3)

**Goal**: [Brief description of what this story delivers]

**Independent Test**: [How to verify this story works on its own]

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US3] Contract test for [endpoint] in tests/contract/test_[name].py
- [ ] T025 [P] [US3] Integration test for [user journey] in tests/integration/test_[name].py

### Implementation for User Story 3

- [ ] T026 [P] [US3] Create [Entity] model in src/models/[entity].py
- [ ] T027 [US3] Implement [Service] in src/services/[service].py
- [ ] T028 [US3] Implement [endpoint/feature] in src/[location]/[file].py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories; final quality validation

- [ ] TXXX [P] Write documentation for all public APIs in docs/
- [ ] TXXX [P] Add/update accessibility tests for UI components (keyboard nav, WCAG compliance)
- [ ] TXXX Code cleanup and refactoring for consistency
- [ ] TXXX Performance optimization across all stories (target ≥10% if possible)
- [ ] TXXX [P] End-to-end performance testing (full FPDL parse → layout → render pipeline)
- [ ] TXXX Security hardening and input validation audit
- [ ] TXXX Observability validation (all critical paths instrumented with structured logging)
- [ ] TXXX Run quickstart.md validation and fix any broken instructions
- [ ] TXXX Final code review sweep for principle compliance (code quality, modularity, testing)
- [ ] TXXX Create performance benchmark baseline for future regression testing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for [endpoint] in tests/contract/test_[name].py"
Task: "Integration test for [user journey] in tests/integration/test_[name].py"

# Launch all models for User Story 1 together:
Task: "Create [Entity1] model in src/models/[entity1].py"
Task: "Create [Entity2] model in src/models/[entity2].py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
