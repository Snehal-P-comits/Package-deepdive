# POC1: Direct Invocation of Requests' Internal Compatibility Check
# This demonstrates how to directly call Requests' internal compatibility
# validation function with hardcoded dependency versions.

from requests import check_compatibility

from compatible.common.logger import log
from compatible.common.helpers import separator


separator()

# Log the purpose of this POC
log("POC1", "Running direct compatibility check")

# Call Requests' internal check_compatibility function with specific versions
# This function validates whether the provided dependency versions are compatible
# with the current version of Requests
check_compatibility(
    "2.7.0",     # urllib3 version - URL handling library
    "3.4.7",     # charset_normalizer version - character encoding detection
    None         # chardet version - deprecated, use charset_normalizer instead
)

# If no exception is raised, the versions are compatible
log("SUCCESS", "Compatibility check completed")

separator()