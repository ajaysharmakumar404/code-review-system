# Code Review System

A modular static code analysis system for Python with an extensible architecture for supporting multiple programming languages. The project analyzes source code using Python's Abstract Syntax Tree (AST) to detect bugs, code smells, style violations, and software quality metrics, while providing actionable suggestions for improving code quality.

## Features

- Static code analysis using Python AST
- Automatic programming language detection
- Detection of common programming bugs
- Identification of code smells
- Coding style analysis
- Software metrics computation
- Actionable improvement suggestions
- Interactive web interface built with Flask
- Modular architecture for future language support (C++ placeholder implemented)

---

## Project Architecture

```
CODE REVIEW SYSTEM
│
├── analyzer/
│   ├── analyzer_factory.py
│   │
│   ├── python/
│   │   ├── analyzer.py
│   │   ├── metrics.py
│   │   ├── bugs.py
│   │   ├── smells.py
│   │   ├── style.py
│   │   ├── suggestions.py
│   │   │
│   │   ├── bugs/
│   │   │   ├── detector.py
│   │   │   ├── import_rules.py
│   │   │   ├── variable_rules.py
│   │   │   ├── function_rules.py
│   │   │   ├── exception_rules.py
│   │   │   ├── loop_rules.py
│   │   │   ├── dangerous_api_rules.py
│   │   │   └── misc_rules.py
│   │   │
│   │   ├── smells/
│   │   │   ├── detector.py
│   │   │   ├── complexity_smells.py
│   │   │   ├── class_smells.py
│   │   │   ├── function_smells.py
│   │   │   ├── file_smells.py
│   │   │   └── documentation_smells.py
│   │   │
│   │   ├── models/
│   │   │   └── issue.py
│   │   │
│   │   └── utils/
│   │       ├── ast_utils.py
│   │       ├── visitors.py
│   │       └── helpers.py
│   │
│   └── cpp/
│       └── (Extensible placeholder)
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Modules

### Bug Detection

Detects common programming mistakes including:

- Unused imports
- Undefined variables
- Duplicate variable assignments
- Empty exception handlers
- Broad exception catching
- Infinite loops
- Dangerous API usage
- Miscellaneous programming errors

---

### Code Smells

Identifies maintainability issues such as:

- High cyclomatic complexity
- Long functions
- Large classes
- Poor documentation
- File-level design issues
- Function-level code smells

---

### Style Analysis

Performs coding style checks including:

- Naming conventions
- Formatting consistency
- General Python coding standards

---

### Metrics

Computes software quality metrics including:

- Lines of Code (LOC)
- Number of Functions
- Number of Classes
- Cyclomatic Complexity
- Comment Density
- Maintainability Indicators

---

### Suggestions Engine

Generates improvement recommendations by combining:

- Bugs detected
- Code smells
- Style violations
- Complexity metrics

into actionable developer suggestions.

---

## Technologies Used

- Python
- Flask
- AST (Abstract Syntax Tree)
- HTML
- CSS
- JavaScript

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Code-Review-System.git
```

Move into the project directory

```bash
cd Code-Review-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## How It Works

1. Upload a Python source file.
2. The system automatically detects the programming language.
3. Python code is parsed using the built-in AST module.
4. Independent analyzers perform:
   - Bug Detection
   - Code Smell Detection
   - Style Analysis
   - Metrics Calculation
5. Results are aggregated into a unified report.
6. Suggestions are generated to improve code quality.

---

## Example Output

```
Analysis Summary

Language: Python

Metrics
-------
Lines of Code: 182
Functions: 12
Classes: 3
Cyclomatic Complexity: 18

Detected Bugs
-------------
✔ Undefined Variable
✔ Unused Import

Code Smells
-----------
✔ Long Function
✔ Large Class

Suggestions
-----------
• Remove unused imports.
• Split long functions.
• Reduce cyclomatic complexity.
```

---

## Future Enhancements

- C++ static code analysis
- Java support
- JavaScript support
- Security vulnerability detection
- Duplicate code detection
- Code quality scoring
- PDF report generation
- CI/CD integration
- Docker support
- GitHub Actions integration

---

## Learning Outcomes

This project demonstrates knowledge of:

- Static Code Analysis
- Abstract Syntax Trees (AST)
- Software Quality Metrics
- Flask Web Development
- Modular Software Design
- Object-Oriented Programming
- Rule-Based Analysis Systems
- Python Programming

---

## Author

**Ajay Kumar Sharma**

M.Tech Mathematics and Computing  
National Institute of Technology Delhi

---

## License

This project is developed for educational and portfolio purposes.