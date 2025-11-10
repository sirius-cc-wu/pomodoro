---
description: "Task list for implementing the Command-Line Pomodoro Timer"
---

# Tasks: Command-Line Pomodoro Timer

**Input**: Design documents from `/home/debian/Projects/pomodoro/specs/001-cli-pomodoro/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Test tasks are included as per the implementation plan.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1)
- Include exact file paths in descriptions

## Phase 1: Setup

**Purpose**: Project initialization and basic structure.

- [x] T001 Create empty files for the project: `pomodoro.py` and `tests/test_pomodoro.py`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

This project is simple and has no foundational tasks that are separate from the main user story.

---

## Phase 3: User Story 1 - Run a complete Pomodoro cycle (Priority: P1) 🎯 MVP

**Goal**: A user can run the application to have a 25-minute work session and a 5-minute break.

**Independent Test**: Run `python pomodoro.py` and observe a full 25/5 minute cycle with notifications, followed by a clean exit.

### Implementation for User Story 1

- [x] T002 [US1] Implement a reusable `countdown` function in `pomodoro.py` that takes a duration and prints the time remaining in `MM:SS` format.
- [x] T003 [US1] Implement the 25-minute 'Work' session timer by calling the `countdown` function in `pomodoro.py`.
- [x] T004 [US1] Implement the 5-minute 'Pause' session timer by calling the `countdown` function in `pomodoro.py`.
- [x] T005 [US1] Add print statements to notify the user at the start and end of the 'Work' and 'Pause' sessions in `pomodoro.py`.
- [x] T006 [US1] Create a `main` function in `pomodoro.py` that orchestrates the work and pause sessions in sequence and ensures the application exits cleanly.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests AFTER implementation for this project, and ensure they PASS.**

- [x] T007 [US1] In `tests/test_pomodoro.py`, write a unit test to verify that the `countdown` function runs for the correct total duration.
- [x] T008 [P] [US1] In `tests/test_pomodoro.py`, write a test to check that the correct notification messages are printed (this may require mocking `print`).

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [x] T009 Add Python docstrings to all functions in `pomodoro.py`.
- [x] T010 Create a `requirements.txt` file and add `pytest` to it.
- [x] T011 Perform a final manual run of the application by executing `python pomodoro.py` to verify its behavior from start to finish.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Can start immediately.
- **User Story 1 (Phase 3)**: Depends on Setup completion.
- **Polish (Phase 4)**: Depends on User Story 1 completion.

### Within User Story 1

- Core logic tasks (T002-T006) should be completed before testing tasks (T007-T008).

### Parallel Opportunities

- The implementation of the core logic and the tests can be done in parallel if desired, but for this small project, a sequential approach is recommended.
- T008 can be worked on in parallel with T007.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1: Setup.
2.  Complete Phase 3: User Story 1.
3.  **STOP and VALIDATE**: Run the tests and the application itself to confirm it works as expected.
4.  Complete Phase 4: Polish.
5.  The feature is now complete.
