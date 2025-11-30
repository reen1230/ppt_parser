<!--
Sync Impact Report:
- Version change: 0.0.0 → 1.0.0
- List of modified principles: None (initial creation)
- Added sections: Core Principles, Development Workflow, Governance
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
- Follow-up TODOs: None
-->
# PPT Parser Constitution

## Core Principles

### I. Code Quality & Simplicity
All code must be clean, readable, and maintainable. Avoid over-engineering and adhere to the YAGNI ("You Ain't Gonna Need It") principle. Code should be self-documenting where possible, with comments reserved for explaining *why*, not *what*.

### II. Rigorous Testing
Every feature or bug fix must be accompanied by comprehensive tests. This includes unit, integration, and end-to-end tests where appropriate. Test-Driven Development (TDD) is strongly encouraged. All tests must pass before a change is merged.

### III. Consistent User Experience
The user interface and experience shall be consistent across the entire application. This applies to visual design, interaction patterns, and terminology. Changes to the UI/UX must be reviewed for consistency.

### IV. Performance by Design
Performance is a key feature. Code must be written with performance in mind. Performance testing should be conducted for any changes that may impact the application's speed or resource consumption.

## Development Workflow

All code changes are submitted via pull requests and must be reviewed by at least one other team member. Automated quality gates, including static analysis and tests, must pass before a PR can be merged.

## Governance

This Constitution is the single source of truth for project principles and supersedes all other practices. Amendments require a pull request, team discussion, and approval. All project activities, including code reviews and feature planning, must align with these principles.

**Version**: 1.0.0 | **Ratified**: 2025-11-30 | **Last Amended**: 2025-11-30