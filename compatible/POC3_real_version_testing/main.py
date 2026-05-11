# POC3: Real Version Testing with Installed Packages
# This demonstrates compatibility checking using the actual installed
# versions of dependencies in your Python environment.

import requests
import urllib3
import charset_normalizer

from compatible.common.logger import log
from compatible.common.helpers import separator


separator()

# Display the actual installed versions of critical dependencies
# These are read from the module metadata at runtime
log("REAL urllib3 VERSION", urllib3.__version__)
log("REAL charset_normalizer VERSION", charset_normalizer.__version__)

print("\nRunning compatibility validation...\n")

# Test that the actual installed versions are compatible with Requests
# This simulates what Requests does internally when you import it
requests.check_compatibility(
    urllib3.__version__,
    charset_normalizer.__version__,
    None
)

# If we reach here without an exception, all dependencies are compatible
log("SUCCESS", "Installed dependencies are compatible")

separator()

