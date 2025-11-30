# Tasks: PPTX to JSON Parser

**Input**: Design documents from `/specs/001-pptx-to-json-parser/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure in `src/` and `tests/` as defined in `plan.md`
- [x] T002 Initialize Python project with a `pyproject.toml` and a `requirements.txt` file containing `python-pptx` and `pytest`
- [x] T003 [P] Configure linting with a default linter (e.g., ruff) in `pyproject.toml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T004 Create data model classes in `src/ppt_parser/models.py` based on `data-model.md`

---

## Phase 3: User Story 1 - Parse PPTX to JSON (Priority: P1) 🎯 MVP

**Goal**: Parse a .pptx file and output its content as a structured JSON.

**Independent Test**: Can be tested by running the CLI tool with a sample `.pptx` file and comparing the output JSON with an expected result.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T005 [P] [US1] Create unit test for the core parsing logic in `tests/unit/test_core.py`. This test should use a sample `.pptx` file and assert the generated JSON structure.
- [x] T006 [P] [US1] Create integration test for the CLI in `tests/integration/test_cli.py`. This test should run the CLI as a subprocess and check the output and exit code for both success and failure cases.

### Implementation for User Story 1

- [x] T007 [US1] Implement the core parsing logic in `src/ppt_parser/core.py`. This will include a `parse_pptx_to_json` function that takes a file path and returns a JSON string.
- [x] T008 [US1] Implement the command-line interface in `src/ppt_parser/__main__.py`. This will handle command-line arguments (the file path) and call the core parsing logic.
- [x] T009 [US1] Add error handling for file not found, corrupted files, and other potential issues in `src/ppt_parser/core.py` and `src/ppt_parser/__main__.py`.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T010 [P] Add docstrings to all functions and classes.
- [x] T011 Code cleanup and refactoring.
- [x] T012 Run `quickstart.md` validation to ensure the documentation is accurate.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed before **Phase 2 (Foundational)**.
- **Phase 2 (Foundational)** must be completed before **Phase 3 (User Story 1)**.
- **Phase 3 (User Story 1)** must be completed before **Phase N (Polish)**.

Within User Story 1, tests (T005, T006) should be written before implementation (T007, T008, T009).
