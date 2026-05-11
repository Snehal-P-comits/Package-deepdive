# def check_compatibility(urllib3_version, chardet_version, charset_normalizer_version):
# check_compatibility() function is a function defined in the requests library that 
# checks whether the versions of its dependencies 
# (like urllib3, chardet, and charset_normalizer) 
# are compatible with the version of requests being used.

# The check_compatibility function is a crucial part of ensuring that the requests library
# operates correctly by verifying that its dependencies are of compatible versions before it is fully loaded.
# This verification is done by calling the function which does the checks and raises exceptions
# if the versions are not compatible by the criteria defined in the function.
# This can be used in other systems or scripts to ensure that the environment has the correct versions of dependencies 
# before running code that relies on requests.

# It raises an AssertionError if any of the dependencies do not meet the required version criteria. 
# This function is typically called internally by requests when it is imported, 
# but it can also be called directly for testing purposes, as shown in the POC examples.

# The function checks the following criteria (in my example code snippets):
# - urllib3 must be at least version 1.21.1
# - chardet must be at least version 3.0.2 and less than 8.0.0, if it is present
# - charset_normalizer must be at least version 2.0.0 and less than 4.0.0, if it is present
# If any of these conditions are not met, an AssertionError is raised, which can be caught and handled by the caller.
# The POC examples demonstrate how to use this function to validate compatibility 
# in different scenarios, such as with hardcoded versions,
#  with intentionally incompatible versions, 
# and with the actual installed versions of dependencies.

'''
HOW TO RUN

From:

Package-deepdive/

run:

POC1
python -m compatible.POC1_direct_invocation.main
this will directly call the check_compatibility function with hardcoded versions to demonstrate how it works.

POC2
python -m compatible.POC2_failure_testing.main
this will intentionally use incompatible versions to show how the function raises an error and what that error looks like.

POC3
python -m compatible.POC3_real_version_testing.main
this will check the actual installed versions of urllib3 and charset_normalizer in your environment to see if they are compatible with requests.

POC4
python -m compatible.POC4_import_tracing.main
this will trace the import process of requests to show when and how the compatibility check is performed during the import of the library.
'''