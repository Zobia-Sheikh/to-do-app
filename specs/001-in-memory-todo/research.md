# Research: In-Memory Python Console Todo Application

## Decision: CLI Framework Choice
**Rationale**: Using Python's built-in `argparse` module for command-line parsing as it's part of the standard library, well-documented, and suitable for simple CLI applications. This aligns with the requirement to avoid external dependencies.

**Alternatives considered**:
- `click` library (more features but adds external dependency)
- `docopt` (simpler but less standard)
- Custom parsing (more complex, reinventing the wheel)

## Decision: Task ID Generation
**Rationale**: Using Python's built-in `uuid` module to generate unique identifiers for tasks. This ensures uniqueness without requiring external dependencies or complex ID management logic.

**Alternatives considered**:
- Sequential integers (simple but requires ID tracking)
- Timestamp-based IDs (could have collisions)
- External libraries like `shortuuid` (adds dependency)

## Decision: In-Memory Storage Structure
**Rationale**: Using Python's built-in `dict` data structure to store tasks in memory with UUIDs as keys. This provides O(1) lookup time and is part of the standard library.

**Alternatives considered**:
- List-based storage (slower lookups)
- Third-party in-memory databases (adds dependencies)
- Global variables without structure (harder to maintain)

## Decision: Task Status Representation
**Rationale**: Using a boolean field `completed` in the Task entity to represent completion status. This is simple, clear, and efficient for the requirements.

**Alternatives considered**:
- Enum-based status (more complex than needed)
- String-based status (less type-safe)
- Separate completed_tasks collection (unnecessary complexity)

## Decision: CLI Command Structure
**Rationale**: Using a simple command structure with subcommands (e.g., `todo add "task"`, `todo list`, `todo complete 1`) which is intuitive and follows common CLI patterns.

**Alternatives considered**:
- Single command with flags (e.g., `todo --add "task"`) (less readable)
- Positional arguments only (less flexible)
- Complex nested commands (overkill for simple todo app)