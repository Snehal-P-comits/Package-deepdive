# POC2: Testing Incompatible Dependency Versions

## Goal
Understand what happens when Requests encounters dependency versions that don't meet its requirements. This is a defensive measure to prevent silent failures.

## What's Happening
Instead of using the actual installed versions, we deliberately pass very old (invalid) versions to `check_compatibility()`. This triggers the error handling logic.

## Error Handling Strategy

### Why Early Validation?
Imagine you install an old version of `urllib3` by accident. Without validation:
- Your code might appear to work at first
- Errors could surface randomly during runtime
- Debugging becomes very difficult

With validation (what Requests does):
- The error is caught immediately when you import Requests
- The error message is clear: "urllib3 version X is required"
- You fix the problem right away

### What Exception Gets Raised?
When incompatible versions are detected, Requests raises an exception (typically `AssertionError` or a custom exception) with a message like:
```
Requests 2.31+ requires urllib3 >= 1.26.0
```

## Key Learning
This is a **fail-fast design pattern**:
- Detect problems early (at import time)
- Make the error message obvious
- Prevent mysterious runtime failures later

This is a best practice in production software because it saves debugging time.