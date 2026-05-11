# Package Deepdive: Exploring Python Package Internals

This project explores the internals of Python packages, specifically focusing on the `requests` library and its dependency management.

## Quick Start for New Users

If you're cloning this repository for the first time:

### Prerequisites
- **Python 3.8+** installed on your system
- **uv** installed: `pip install uv` (or see [installation guide](https://github.com/astral-sh/uv?tab=readme-ov-file#installation))

### Setup (One-time)
```bash
# Clone the repository
git clone <your-repo-url>
cd "Package-deepdive"

# Install all dependencies using uv
uv sync
```

That's it! `uv sync` will:
1. Create a virtual environment automatically
2. Install all dependencies from `pyproject.toml`
3. Generate a reproducible lock file (`uv.lock`)

## Running the Proof of Concepts (POCs)

### Run All POCs at Once
```bash
uv run python run_all_pocs.py
```

### Run Individual POCs
```bash
# POC1: Direct compatibility check
uv run python -m compatible.POC1_direct_invocation.main

# POC2: Testing with incompatible versions
uv run python -m compatible.POC2_failure_testing.main

# POC3: Real version testing with installed packages
uv run python -m compatible.POC3_real_version_testing.main

# POC4: Import tracing (understanding Python imports)
uv run python -m compatible.POC4_import_tracing.main
```

## What Each POC Teaches You

| POC | Focus | What You Learn |
|-----|-------|---|
| **POC1** | Direct Invocation | How to call Requests' internal compatibility checks |
| **POC2** | Failure Testing | How packages validate and fail-fast with bad dependencies |
| **POC3** | Real Versions | How to verify your actual environment is compatible |
| **POC4** | Import Tracing | What happens when Python imports a module |

## Project Structure

```
Package-deepdive/
├── pyproject.toml               # Project metadata & dependencies (reproducible)
├── uv.lock                      # Locked dependency versions (reproducible)
├── .gitignore                   # Git ignore rules
├── run_all_pocs.py              # Script to run all POCs
├── compatible/
│   ├── common/
│   │   ├── __init__.py
│   │   ├── helpers.py           # Print formatting utilities
│   │   └── logger.py            # Simple logging function
│   ├── POC1_direct_invocation/
│   │   ├── main.py              # Direct compatibility check code
│   │   └── notes.md             # Detailed learning notes
│   ├── POC2_failure_testing/
│   │   ├── main.py              # Error handling code
│   │   └── notes.md             # Detailed learning notes
│   ├── POC3_real_version_testing/
│   │   ├── main.py              # Environment validation code
│   │   └── notes.md             # Detailed learning notes
│   └── POC4_import_tracing/
│       ├── main.py              # Import behavior code
│       └── notes.md             # Detailed learning notes
└── .venv/                       # Virtual environment (auto-created by uv)
```

## Key Concepts You'll Encounter

### 1. **Dependency Management**
Python packages can depend on other packages. Requests depends on `urllib3` and `charset-normalizer`. Managing versions is critical.

### 2. **Fail-Fast Design**
Instead of letting errors happen randomly during runtime, Requests checks dependencies immediately at import time. This catches problems early.

### 3. **Import-Time Execution**
In Python, importing a module **executes** its code. This is not just "loading" code—it runs initialization logic, validation, and setup.

### 4. **Version Compatibility**
Not all versions of dependencies work together. Requests validates that `urllib3 >= 1.26.0` and `charset-normalizer >= 2.0` are installed.

## Common Commands

### Working with Dependencies
```bash
# Add a new dependency
uv add pytest

# Update all dependencies to latest
uv sync --upgrade

# View installed packages
uv pip list
```

### Running Code
```bash
# Run any Python command in the virtual environment
uv run python script.py

# Run an interactive Python shell
uv run python

# Run a specific module
uv run python -m module.name
```

### Manual Virtual Environment Activation
If you prefer to activate the virtual environment manually:

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
python -m compatible.POC1_direct_invocation.main
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
python -m compatible.POC1_direct_invocation.main
```

**Linux/macOS:**
```bash
source .venv/bin/activate
python -m compatible.POC1_direct_invocation.main
```

## Understanding the Code

Each POC has:
- **main.py**: The executable code with detailed comments
- **notes.md**: In-depth learning material explaining concepts

Start with POC1, read its `notes.md`, run the code, then move to POC2, and so on.

## Troubleshooting

### "uv command not found"
Install uv: `pip install uv`

### "Python version too old"
This project requires Python 3.8+. Check your version: `python --version`

### "Permission denied" on Linux/macOS
Make scripts executable: `chmod +x run_all_pocs.py`

### Dependency conflicts
Clear and reinstall: `uv sync --refresh`

## Contributing

To maintain reproducibility when contributing:
1. Always use `uv add` when adding dependencies (not manual edits to `pyproject.toml`)
2. Commit both `pyproject.toml` and `uv.lock` to Git
3. Include a notes.md file explaining your POC

## Resources

- [Requests Documentation](https://requests.readthedocs.io/)
- [urllib3 Documentation](https://urllib3.readthedocs.io/)
- [Python Import System](https://docs.python.org/3/reference/import.html)
- [uv - Fast Python Package Manager](https://github.com/astral-sh/uv)
- [PEP 508 - Dependency Specification](https://peps.python.org/pep-0508/)
source .venv/bin/activate  # Unix
```