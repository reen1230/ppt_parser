# Feature Specification: PPTX to JSON Parser

**Feature Branch**: `001-pptx-to-json-parser`
**Created**: 2025-11-30
**Status**: Draft
**Input**: User description: "給一個 .pptx 檔案路徑，輸出乾淨的 JSON，後面 AI 和 Redmine 都吃這個格式"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Parse PPTX to JSON (Priority: P1)

As a developer, I want to provide a path to a .pptx file and receive a structured JSON output containing the slide content, so that I can easily feed this data into other systems like AI models or Redmine.

**Why this priority**: This is the core functionality of the feature.

**Independent Test**: This can be tested by running the tool with a sample .pptx file and verifying that the generated JSON is well-formed and accurately represents the content of the presentation.

**Acceptance Scenarios**:

1.  **Given** a valid file path to a .pptx file, **When** the user runs the parser, **Then** the system outputs a valid JSON string to standard output.
2.  **Given** an invalid file path, **When** the user runs the parser, **Then** the system outputs a clear error message to standard error and exits with a non-zero status code.
3.  **Given** a path to a corrupted .pptx file, **When** the user runs the parser, **Then** the system outputs a clear error message to standard error and exits with a non-zero status code.

---

### Edge Cases

- What happens when the .pptx file is password-protected?
- How does the system handle very large .pptx files (e.g., > 1GB)?
- How does the system handle .pptx files with embedded objects (e.g., Excel charts, videos)?
- What happens if the file permissions do not allow reading the file?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST accept a single command-line argument: the local file path to a `.pptx` file.
- **FR-002**: The system MUST parse the textual content from all slides and shapes within the presentation.
- **FR-003**: The system MUST extract images and represent them in the JSON as a Base64 encoded string.
- **FR-004**: The system MUST preserve the structure of the presentation, including the order of slides and the content within them.
- **FR-005**: The system MUST output a single, well-formed JSON object to standard output upon successful parsing.
- **FR-006**: The JSON output schema MUST be clearly defined and documented.
- **FR-007**: The system MUST handle common errors gracefully, including file not found, invalid file format, and permission errors, providing clear messages to stderr.

### Key Entities *(include if feature involves data)*

- **Presentation**: Represents the entire `.pptx` file. Contains a list of `Slide` objects.
- **Slide**: Represents a single slide in the presentation. Contains its slide number and a list of `Content` objects.
- **Content**: A polymorphic object representing a piece of content on a slide. It could be a `TextBlock` or an `Image`.
- **TextBlock**: Represents a block of text with its content and properties (e.g., position, size).
- **Image**: Represents an image with its data and properties (e.g., position, size, format).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 99% of standard `.pptx` files (containing text and images) are parsed without data loss or corruption.
- **SC-002**: The generated JSON can be successfully and consistently consumed by a downstream Python script (for AI) and a Ruby script (for Redmine).
- **SC-003**: The processing time for a 50-slide presentation with ~100 images should be under 15 seconds on a standard developer machine.
- **SC-004**: The command-line tool has a clear `--help` message explaining its usage and options.