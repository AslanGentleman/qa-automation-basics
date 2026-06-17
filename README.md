# QA Automation Basics

A beginner-friendly QA automation project using **Python** and **Pytest**.

The goal is to demonstrate basic test automation concepts that are useful for a QA Tester / QA Jr. portfolio.

## What this project tests

- Login validation rules
- Shopping cart calculations
- Bug report data validation

## Repository structure

```text
qa-automation-basics/
├── README.md
├── requirements.txt
├── pytest.ini
├── .gitignore
├── src/
│   └── qa_basics/
│       ├── __init__.py
│       ├── login_validator.py
│       ├── cart.py
│       └── bug_report.py
├── tests/
│   ├── test_login_validator.py
│   ├── test_cart.py
│   └── test_bug_report.py
└── docs/
    ├── test-plan.md
    └── test-cases.md
```

## How to run

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate it

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run tests

```bash
pytest
```

## Skills demonstrated

- Python basics
- Pytest
- Test case design
- Positive and negative tests
- Boundary testing
- Data validation
- QA documentation

## Author

Eric Correa Cavalheiro  
GitHub: [AslanGentleman](https://github.com/AslanGentleman)
