# Implementation Plan: Console-based Todo Application (Phase I)

## Technical Context

**Project**: In-memory console-based Todo application (Phase I of "The Evolution of Todo")
**Target audience**: Computer science students and junior developers learning spec-driven, AI-assisted software development
**Focus**: Building a fully functional, in-memory, command-line todo app using spec-first AI development

### Technology Stack
- **Language**: Python 3.13+
- **Package Manager**: UV
- **Dependencies**: Standard library only (no external packages in Phase I)
- **Storage**: In-memory only (no files, databases, or persistence)
- **Architecture**: Clean architecture with separation into models, UI, and logic modules

### Constraints
- No manual coding allowed — all source must originate from Claude Code executions
- In-memory storage only (no files, databases, or persistence)
- Must follow clean architecture principles
- Code must be PEP8 compliant and fully type-annotated
- Must use Black formatter and mypy type checking

## Constitution Check

Based on the project constitution, this implementation plan adheres to:

- **Spec-driven development**: All code will align with and reference written specs in `specs/`
- **Reproducibility**: All architecture decisions, prompts, and design choices will be traceable in `specs/` or `history/`
- **Testability**: Though tests are deferred to later phases, the architecture will support testability
- **Clean, maintainable code**: Code will be PEP8-compliant, fully type-annotated, modular, and readable
- **Progressive enhancement**: The architecture will support seamless evolution to future phases

## Phase 0: Research & Unknown Resolution

### Completed Research
- **Task representation**: Using `@dataclass` with `id: int`, `title: str`, `description: str`, `completed: bool`
- **Task ID generation**: Auto-incrementing integer managed by service layer
- **User interaction model**: Menu-driven interface with numbered options
- **Error handling strategy**: Using `print()` for UX errors with return to main menu
- **Project structure**: Modular structure with separate modules for models, UI, and logic

## Phase 1: Design & Architecture

### Data Model
- **Task Entity**: Contains id, title, description, and completion status
- **TaskManager Service**: Manages task lifecycle with separate lists for completed/incomplete tasks
- **Validation**: Title and description required, ID uniqueness enforced

### Module Structure
```
src/
└── todo/
    ├── __init__.py
    ├── models/
    │   ├── __init__.py
    │   └── task.py
    ├── logic/
    │   ├── __init__.py
    │   └── task_manager.py
    └── ui/
        ├── __init__.py
        └── console_ui.py
```

### API Contracts
- Internal module interfaces defined in contracts/app-contract.md
- Clear separation between models, business logic, and UI layers

## Phase 2: Implementation Approach

### Agentic Dev Stack Workflow
1. Finalize spec in `specs/1-console-todo-app/spec.md`
2. Generate this plan (`specs/1-console-todo-app/plan.md`)
3. Decompose into atomic tasks with IDs (e.g., `TASK-101: Implement Task model`)
4. Execute each task via Claude Code using prompts in `CLAUDE.md`
5. Assemble output into `/src` structure

### Quality Validation
- **Functional validation**: App launches, displays menu, all 5 operations work end-to-end
- **Spec alignment**: Every feature maps to a clause in the specification
- **AI workflow fidelity**: All code originates from Claude Code invocations
- **Architecture compliance**: No cross-module leakage, clean separation of concerns

## Implementation Tasks Overview

### Core Models (TASK-001-TASK-003)
- TASK-001: Implement Task dataclass with validation
- TASK-002: Create Task factory functions
- TASK-003: Implement Task utility methods

### Business Logic (TASK-004-TASK-008)
- TASK-004: Implement TaskManager class
- TASK-005: Implement add_task method
- TASK-006: Implement list_tasks method
- TASK-007: Implement update_task method
- TASK-008: Implement delete_task method
- TASK-009: Implement mark_complete/mark_incomplete methods

### User Interface (TASK-010-TASK-014)
- TASK-010: Implement ConsoleUI class
- TASK-011: Implement main application loop
- TASK-012: Implement menu display
- TASK-013: Implement all menu option handlers
- TASK-014: Implement error handling in UI

### Integration & Testing (TASK-015-TASK-016)
- TASK-015: Integrate all components
- TASK-016: Perform end-to-end validation

## Tooling Configuration

### Code Formatting
- Black formatter for consistent code style
- Configuration in pyproject.toml

### Type Checking
- mypy for static type checking
- Configuration in pyproject.toml

### Project Setup
- UV for virtual environment and dependency management
- pyproject.toml with project metadata and dependencies

## Deliverables Checklist

### Required Artifacts
- [ ] `constitution.md` (completed)
- [ ] `specs/` directory with all specifications (completed)
- [ ] `history/` directory with all prompt history (completed)
- [ ] `/src/todo/` with models, ui, logic modules (in progress)
- [ ] `README.md` with setup and run instructions (pending)
- [ ] `CLAUDE.md` with full prompt log (pending)
- [ ] Working interactive console app (pending)

### Success Criteria Validation
- [ ] Phase I app runs interactively in terminal with full CRUD+List functionality
- [ ] 100% spec compliance with no functionality beyond spec
- [ ] Clear separation of concerns (models, ui, logic modules)
- [ ] All code is PEP8 compliant and fully type-annotated
- [ ] Architecture supports seamless evolution to Phase II