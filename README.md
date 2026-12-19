# CI Test Automation Lab

This repository is a practical learning project for CI/CD, test automation, GitHub Actions, Docker, and pytest.

Phase 1 contains a small Python application that filters communication messages by protocol, plus local unit tests.

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run unit tests

From the repository root, with the virtual environment activated:

```bash
python -m pytest -v
```
