# POC4: Tracing the Import Lifecycle of Requests
# This demonstrates the execution flow that happens when you import the
# requests module. The import process is not just loading code; it's
# executing initialization logic.

from compatible.common.logger import log
from compatible.common.helpers import separator


separator()

log("POC4", "Tracing Requests import lifecycle")

print("\nBefore importing requests...\n")

# When we execute this line, Python:
# 1. Finds the requests package
# 2. Executes requests/__init__.py
# 3. Runs all code in that file (imports, compatibility checks, setup)
# 4. Makes the 'requests' module available
import requests

print("\nAfter importing requests...\n")

# At this point, Requests has already:
# - Validated dependencies
# - Loaded submodules (models, auth, hooks, etc.)
# - Set up default configuration
# If we're here, everything passed validation
log("REQUESTS VERSION", requests.__version__)

separator()