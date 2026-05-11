# POC1: Direct Invocation of Internal Compatibility Function

## Goal
Demonstrate how to directly access and invoke Requests' internal `check_compatibility()` function to validate specific dependency versions.

## What's Happening
When you import `requests`, it automatically runs compatibility checks on its dependencies during module initialization. However, Requests also exposes this checking function so you can:
- Test compatibility with arbitrary versions
- Verify your environment before using Requests
- Understand what versions are actually required

## Key Concepts

### The `check_compatibility()` Function
- **Location**: Inside `requests/__init__.py` 
- **Purpose**: Validates that critical dependencies meet version requirements
- **Parameters**: 
  - `urllib3_version`: Must be >=1.26.0 (handles all HTTP communication)
  - `charset_normalizer_version`: Must be >=2.0 (handles character encoding detection)
  - `chardet_version`: Deprecated (kept for backward compatibility)
- **Behavior**: Raises an exception if versions are incompatible

## Why This Matters
Requests is a "batteries-included" library that depends heavily on `urllib3`. If the wrong versions are installed, you might get cryptic errors later. Requests validates early (fail-fast) to catch problems immediately.

## What You Learn
1. Python packages can expose their internal functions for inspection
2. Dependency management is critical in Python
3. Version checking happens at import time by default