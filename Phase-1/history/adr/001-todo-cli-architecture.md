# ADR: Todo CLI Application Architecture

## Status
Accepted

## Context
We need to build an authenticated, menu-based, in-memory Todo CLI application using Python 3.12. The application must follow security-by-design principles with no hardcoded credentials, use in-memory storage only, and provide both numeric menu navigation and natural language command support.

## Decision

### Technology Stack
- Python 3.12 as the primary language
- Standard library only (no external dependencies)
- Object-oriented design with a main TodoApp class

### Data Storage Architecture
- In-memory storage using Python dictionaries
- Separate storage for users and todos
- User-specific todo lists with isolation
- No persistent storage (files, databases)

### Authentication System
- In-memory user registration/login system
- Username/password authentication
- Session management via current_user attribute
- Randomized greeting messages for personalization

### User Interface
- Menu-driven interface with numeric options (1-7)
- Natural language command parsing with keyword matching
- Input validation and error handling
- Clean, user-friendly console output

### Security Approach
- No hardcoded credentials or users
- In-memory only credential storage
- User session isolation
- Input validation for all user inputs

## Alternatives Considered

1. **Persistent Storage Options**:
   - Files (JSON, CSV)
   - Database (SQLite, etc.)
   - Chosen: In-memory only to meet requirements

2. **Authentication Methods**:
   - Third-party authentication
   - Token-based
   - Chosen: Simple username/password in-memory

3. **Interface Approaches**:
   - Command-line arguments
   - GUI interface
   - Chosen: Menu-based CLI with natural language support

## Consequences

### Positive
- Simple, clean architecture
- No external dependencies
- Easy to understand and maintain
- Meets all security requirements
- User-friendly interface with dual input methods

### Negative
- Data is lost when application exits
- No data persistence across sessions
- Limited scalability (single-user focused)

## Notes
This architecture successfully meets all requirements from the project constitution while maintaining simplicity and security.