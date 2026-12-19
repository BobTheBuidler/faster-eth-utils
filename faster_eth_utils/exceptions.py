"""
faster-eth-utils exceptions always inherit from eth-utils exceptions, so porting to faster-eth-utils
does not require any change to your existing exception handlers. They will continue to work.
"""

import eth_utils.exceptions
from mypy_extensions import (
    mypyc_attr,
)


# This must stay a non-native class. eth-utils is not installed in the build
# environment on 32-bit Linux (see pyproject.toml), so mypyc cannot see the base
# class there. A native class would be laid out as a bare object instead of an
# exception and crash the interpreter as soon as it is instantiated.
@mypyc_attr(native_class=False)
class ValidationError(eth_utils.exceptions.ValidationError):  # type: ignore[misc]
    """
    Raised when something does not pass a validation check.
    """
