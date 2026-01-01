# ADR: Modular Architecture for Todo CLI Application

## Status
Accepted

## Context
We need to restructure the Todo CLI application to follow the modular architecture specified in the detailed requirements. The application must have separate modules for authentication, data management, and user interface to ensure clean separation of concerns and maintainability.

## Decision

### Modular Architecture Structure
- **`auth.py`**: Authentication management with AuthManager class
  - Handles user login/registration
  - Manages in-memory user storage
  - Enforces max 3 login attempts
  - Provides personalized greetings

- **`data.py`**: Data management with TaskManager class
  - Handles task creation, retrieval, update, and deletion
  - Manages in-memory task storage per user
  - Provides auto-incremented task IDs
  - Implements task status toggling

- **`ui.py`**: User interface with UIMenu class
  - Handles menu display and user input
  - Implements natural language command parsing
  - Provides user-friendly messages and confirmations
  - Manages menu flow and navigation

- **`main.py`**: Application coordination
  - Orchestrates the other modules
  - Implements the main application loop
  - Coordinates authentication, data, and UI flows

### Data Model
- **Task Class**: Represents individual tasks with ID, title, description, and completion status
- **Visual Indicators**: [✔] for complete, [ ] for incomplete tasks
- **In-Memory Storage**: Using Python dictionaries for user and task data

### Natural Language Processing
- Keyword-based parsing with prioritization
- Support for both specific and general commands
- Fallback to number-based menu options

## Alternatives Considered

1. **Monolithic Approach**:
   - Pros: Simpler initial implementation
   - Cons: Harder to maintain, test, and extend
   - Chosen: Modular approach for better maintainability

2. **Different Module Boundaries**:
   - Considered combining auth and data modules
   - Chosen: Separate modules for clear separation of concerns

3. **Command Parsing Approaches**:
   - Regular expressions vs keyword matching
   - Chosen: Keyword matching for simplicity and readability

## Consequences

### Positive
- Clear separation of concerns
- Easier to test individual components
- Better maintainability and extensibility
- Follows the specified modular architecture
- Each module has single responsibility

### Negative
- Slightly more complex initial setup
- More files to manage
- Potential for over-engineering simple features

## Notes
This modular architecture successfully meets all requirements from the detailed specification while maintaining simplicity and clarity. The implementation follows Python best practices and is suitable for beginner developers to understand and extend.