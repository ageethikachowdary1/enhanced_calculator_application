# Enhanced Calculator Application (Module 5)

## Project Overview

This project is an advanced command-line calculator application built in Python as part of the Module 5 assignment.

It demonstrates:

- Object-oriented programming
- Advanced design patterns (Factory, Strategy, Observer, Memento, Facade)
- Data management using pandas
- Persistent CSV history
- Structured error handling
- Automated testing with pytest
- 100% test coverage enforcement
- Continuous integration using GitHub Actions

The application runs in a REPL (Read–Eval–Print Loop) environment and supports undo/redo functionality along with history persistence.

---

## Features

### Supported Operations
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Power (^)
- Root (root)

### Commands
- help → display usage instructions
- history → show calculation history
- clear → clear calculation history
- undo → undo last action
- redo → redo last undone action
- save → save history to CSV
- load → load history from CSV
- exit → close the application

---

## Design Patterns Implemented

### Factory Pattern
OperationFactory dynamically creates operation objects based on user input.

### Strategy Pattern
DefaultStrategy executes operations through a consistent interface.

### Observer Pattern
AutoSaveObserver automatically saves history when auto-save is enabled.

### Memento Pattern
MementoManager stores snapshots of history to support undo and redo.

### Facade Pattern
Calculator class provides a simplified interface hiding internal system complexity.

---

## Data Management with pandas

- Calculation history is stored in a pandas DataFrame.
- History can be saved and loaded as CSV files.
- Column integrity is validated during load.
- Efficient tabular display of previous calculations.

---

## Error Handling

The project uses both:

### LBYL (Look Before You Leap)
- Prevents division by zero
- Prevents invalid root operations

### EAFP (Easier to Ask Forgiveness than Permission)
- Handles invalid numeric inputs
- Handles configuration errors
- Handles file loading failures gracefully

---

## Project Structure

```bash
enhanced-calculator/
├── app/
│   ├── __init__.py
│   ├── calculation.py
│   ├── calculator_config.py
│   ├── calculator_memento.py
│   ├── calculator_repl.py
│   ├── exceptions.py
│   ├── history.py
│   ├── input_validators.py
│   └── operations.py
├── tests/
│   ├── conftest.py
│   ├── test_calculation.py
│   ├── test_calculator_config.py
│   ├── test_calculator_memento.py
│   ├── test_calculator_repl.py
│   ├── test_exceptions.py
│   ├── test_history.py
│   └── test_operations.py
├── .github/workflows/python-app.yml
├── pytest.ini
├── requirements.txt
└── README.md
```
---

## Setup Instructions

### Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:
pip install -r requirements.txt

---

## Running the Application

python -m app.calculator_repl

Example:

Operation (+, -, *, /, ^, root) or command: +
Enter first number: 2
Enter second number: 3
Result: 5.0

Operation (+, -, *, /, ^, root) or command: history
(shows pandas table)

Operation (+, -, *, /, ^, root) or command: exit
Goodbye!

---

## Testing

### Run tests

```bash
pytest
```

Run with coverage:
pytest --cov=app --cov-branch --cov-report=term-missing

Coverage Requirement:
100% line and branch coverage enforced.

---

## Continuous Integration

GitHub Actions workflow:

- Installs dependencies
- Runs all tests
- Enforces 100% coverage
- Fails workflow if coverage drops below threshold

Workflow file:
.github/workflows/python-app.yml

---

## Technologies Used

- Python
- pandas
- pytest
- pytest-cov
- python-dotenv
- Git
- GitHub
- GitHub Actions

---

## License

This project is developed for academic purposes.
