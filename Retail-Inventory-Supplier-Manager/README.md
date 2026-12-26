# Retail Inventory and Supplier Manager

A beginner-friendly Python CLI + SQLite project for a five-student team.

## Features
- Product management
- Supplier management
- Stock-in and stock-out
- Stock movement history
- Low-stock alerts
- SQLite data storage

## Requirements
- Python 3.9 or later
- Git (for team collaboration)

SQLite is included with standard Python; no extra package is required.

## Run on Windows
Open PowerShell in this folder and run:

```powershell
python -m src.main
```

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Suggested team split
1. Student 1: CLI and menu (`src/main.py`)
2. Student 2: Models and product/supplier requirements (`src/models.py`)
3. Student 3: Business rules and validation (`src/services.py`)
4. Student 4: SQLite and repository (`src/repository.py`)
5. Student 5: Tests and documentation (`tests/`, `docs/`)

Everyone should review and test the combined application. Before pushing, pull the latest approved changes and follow your team's branch and merge rules.

## Git note
All five students can clone the repository, but pushing to the same GitHub repository requires write access. If a student is not a collaborator, they can fork the repository and create a pull request, or the owner can grant access.
