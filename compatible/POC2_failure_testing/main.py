# POC2: Testing with Incompatible Dependency Versions
# This demonstrates what happens when Requests encounters dependencies
# that don't meet its minimum version requirements.

from requests import check_compatibility

from compatible.common.logger import log
from compatible.common.helpers import separator


separator()

log("POC2", "Testing incompatible versions")

# Intentionally use invalid (too old) versions to trigger an error
try:
    check_compatibility(
        "0.0.1",     # Very old urllib3 version (intentionally invalid)
        "0.0.1",     # Very old charset_normalizer version (intentionally invalid)
        None
    )

# Catch and display the error that Requests throws
except Exception as e:
    # Log what type of exception was raised (e.g., AssertionError, ValueError, etc.)
    log("ERROR TYPE", type(e).__name__)
    
    # Log the human-readable error message
    log("ERROR MESSAGE", str(e))

separator()