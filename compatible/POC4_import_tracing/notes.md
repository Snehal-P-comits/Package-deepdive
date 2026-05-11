# POC4: Tracing the Requests Import Lifecycle

## Goal
Understand what happens "behind the scenes" when you run `import requests`. Python imports are not just loading code—they execute initialization logic.

## What's Happening
When you execute `import requests`, Python:

1. **Finds the Package**: Searches `sys.path` for the `requests` directory
2. **Executes `__init__.py`**: The `requests/__init__.py` file is the entry point
3. **Runs Initialization Code**: Everything in that file gets executed:
   - Module-level imports
   - Compatibility checks
   - Version checks
   - Default configuration setup
4. **Returns the Module**: If all initialization succeeds, `requests` is now available

## The `requests/__init__.py` File
This is the "startup script" for the Requests package. To understand Requests deeply, you **must** read this file because it:
- Shows which submodules are part of the public API
- Demonstrates how compatibility is validated
- Reveals what warnings are issued to users
- Shows the initialization order

## How to Investigate Further

### View the Init File
```bash
cat .venv/Lib/site-packages/requests/__init__.py
```

### Add Debug Tracing
You can modify the init file temporarily to add print statements:
```python
# At the start of __init__.py
print("[DEBUG] Starting Requests import...")

# Before compatibility check
print("[DEBUG] Running compatibility validation...")

# After imports
print("[DEBUG] Requests initialized successfully")
```

## Key Learning
**Python import statements execute code.** This is unlike compiled languages where imports just link pre-compiled code. In Python:
- Package initialization runs at import time
- Setup logic, validation, and warnings happen immediately
- Errors during import prevent the module from loading

This is why understanding `__init__.py` files is crucial for mastering Python packages.