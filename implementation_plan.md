# GitHub Deployment Preparation Plan

The goal is to prepare the Smart Story Visualization Agent codebase for GitHub by securing API keys and setting up standard Git practices.

## User Review Required

> [!CAUTION]
> I will be refactoring `backend/config.py` to use a `.env` file. This is CRITICAL to prevent your API keys from being leaked on GitHub.

## Proposed Changes

### Configuration Security

#### [NEW] [.gitignore](file:///c:/Users/monica%20J/.gitignore)
Standard ignore list for Python and Node.js (e.g., `node_modules`, `__pycache__`, `.env`, `.log`).

#### [NEW] [backend/.env.example](file:///c:/Users/monica%20J/backend/.env.example)
A template for environment variables with placeholders for API keys.

#### [NEW] [backend/.env](file:///c:/Users/monica%20J/backend/.env)
Actual file containing your current API keys (ignored by Git).

#### [MODIFY] [backend/config.py](file:///c:/Users/monica%20J/backend/config.py)
Update to read values using `os.getenv()`.

### Git Initialization

#### [NEW] Git Repository
Initialize git, add all files, and create an initial commit.

## Verification Plan

### Automated Tests
- Run `backend/main.py` locally and ensure it still reads the keys correctly from the `.env` file.

### Manual Verification
- Verify that `git status` shows `.env` and `node_modules` as untracked/ignored.
