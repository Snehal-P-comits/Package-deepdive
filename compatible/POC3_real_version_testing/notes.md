# POC3: Real Version Testing with Installed Packages

## Goal
Validate that the dependencies actually installed in your Python environment are compatible with Requests.

## What's Happening
Instead of hardcoding version numbers (like in POC1) or using intentionally bad versions (like in POC2), this POC:
1. Imports the real packages: `urllib3`, `charset_normalizer`
2. Reads their actual `__version__` attributes
3. Passes those real versions to `check_compatibility()`

## Why This Matters

### Environment-Driven Development
Every Python environment is different:
- Your local machine might have urllib3 2.7.0
- Your colleague's machine might have urllib3 2.1.0
- Your production server might have urllib3 1.26.5

This POC shows how to **verify your specific environment** is compatible.

### How to Inspect Package Versions
```python
import urllib3
print(urllib3.__version__)  # Returns "2.7.0" (or whatever is installed)
```

Every Python package stores its version in a `__version__` attribute.

## Practical Application
When deploying Requests to a new environment:
1. Check what versions are installed: `pip list`
2. Use this script to verify compatibility
3. If incompatible, run `pip install --upgrade urllib3` (etc.)

## Key Learning
Dependency compatibility is **environment-specific**, not just code-specific. You need to validate the actual installed versions, not just assume they'll be correct.