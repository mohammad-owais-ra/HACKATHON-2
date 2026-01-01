# Final Todo CLI App Specification

## Feature: Menu-based, authenticated, in-memory Todo CLI application

### Overview
Build a Python-based command-line todo application that requires authentication and provides a menu-driven interface for managing tasks. The application stores all data in-memory only, with no persistent storage. The implementation follows a modular architecture with separate components for authentication, data management, and user interface.

### User Stories

#### Authentication
- As a user, I want to register for an account so that I can use the todo application securely
- As a user, I want to login to my account so that I can access my personal todo list
- As a user, I want to receive a personalized greeting when I log in
- As a user, I want to be limited to 3 login attempts to enhance security

#### Todo Management
- As a user, I want to add new tasks with title and description so that I can track what I need to do
- As a user, I want to view all my tasks with clear status indicators so that I can see what I have to do
- As a user, I want to update task details so that I can modify my tasks as needed
- As a user, I want to delete tasks by ID with confirmation so that I can remove completed or unnecessary tasks
- As a user, I want to mark tasks as complete/incomplete so that I can track my progress

#### Navigation
- As a user, I want to navigate using menu numbers (1-6) so that I can easily select options
- As a user, I want to use natural language commands so that I can interact more naturally with the app
- As a user, I want clear prompts and confirmations for all operations

### Functional Requirements

#### Authentication System
- The application must prompt for "Enter your name:" and "Enter your password:"
- For new users: store name and password in memory for current session only
- For existing users: validate password against in-memory storage
- On success: greet user with randomized greeting (e.g., "Hello {name}!", "Welcome back, {name}!")
- On failure: show error and allow retry up to 3 attempts max
- After 3 failed attempts: exit application
- Each user must have isolated task storage

#### Menu System
- Display main menu with options 1-6 when prompted
- Accept numeric input (1-6) or full natural language commands
- Natural language commands include:
  - "add a task", "create task", "new task", "make task" → Option 1
  - "list tasks", "show tasks", "view tasks", "display tasks" → Option 2
  - "update task", "edit task", "modify task", "change task" → Option 3
  - "delete task", "remove task", "del task" → Option 4
  - "toggle complete", "mark complete", "complete task", "finish task" → Option 5
  - "exit", "quit", "bye", "goodbye", "end" → Option 6
- Show friendly error messages for invalid input
- Redisplay menu after every action until exit

#### Task Management
- Tasks must have auto-generated unique ID, title (required), description (optional), and status (boolean)
- Add Task: Prompt for title and description, assign auto-incremented ID, confirm addition
- List Tasks: Show all tasks with clear visual indicators [✔] for complete, [ ] for incomplete, format: "ID | Title | Status"
- Update Task: Prompt for task ID, allow title/description update, confirm update
- Delete Task: Prompt for task ID, ask for confirmation "Are you sure? (y/n)", confirm deletion
- Toggle Complete: Prompt for task ID, switch between complete/incomplete, confirm new status

#### Exit Behavior
- Option 6 or "exit" command triggers exit
- Show confirmation message: "Thank you for using Todo CLI App. Goodbye!"
- Show session end message: "Your session has ended."
- Terminate cleanly without errors

### Technical Specifications

#### Architecture
- Modular design with separate modules:
  - `/src/auth.py` → Authentication management
  - `/src/data.py` → Task storage & manipulation
  - `/src/ui.py` → Menu & user interface
  - `/src/main.py` → Application coordination
- All data stored in-memory only (no persistent storage)
- Python 3.12+ required
- UV environment management
- Code generated via Claude Code (no manual boilerplate)

#### Code Quality
- Readable and beginner-friendly
- Spec-traceable implementation
- Robust error handling for invalid input
- Clear separation of concerns between modules

### User Experience Standards
- Personalized greetings with variety each session
- Clear prompts and error messages with emoji indicators
- Friendly confirmations for all operations
- Menu always accessible after an action
- Confirmation required for destructive operations (delete)

### Deliverables
- `/src/` → Modular Python source code (auth.py, data.py, ui.py, main.py)
- `/specs/history/` → All specification versions
- `README.md` → Setup & usage instructions
- `CLAUDE.md` → Claude Code implementation workflow
- `pyproject.toml` → Python project configuration
- `/sp.constitution` → Governing principles

### Success Criteria
- User authentication works without hardcoding (max 3 attempts)
- Menu-driven interactive CLI fully functional (options 1-6)
- All 5 core features implemented correctly (add, list, update, delete, toggle)
- Natural language commands work as specified
- Friendly, clear, error-free user interaction
- Code clean, modular, and traceable to specs
- Exit flow terminates session gracefully with confirmation

### Constraints & Prohibitions
- ❌ No argument-based commands (e.g., --add, --delete)
- ❌ No persistent storage (files, databases, etc.)
- ❌ No GUI or web interface
- ❌ No manual code outside Claude Code generation
- ❌ No hardcoded credentials or users
- ❌ No external dependencies beyond Python standard library