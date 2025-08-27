#!/usr/bin/env python
##############################################################################
#
# (c) 2025 ECM35.
# All rights reserved.
#
# File coded by: Long Yang, Simon Billinge.
#
# See GitHub contributions for a more detailed list of contributors.
# https://github.com/dragonyanglong/ecm-demo/graphs/contributors  # noqa: E501
#
# See LICENSE.rst for license information.
#
##############################################################################
"""Definition of __version__."""

#  We do not use the other three variables, but can be added back if needed.
#  __all__ = ["__date__", "__git_commit__", "__timestamp__", "__version__"]

# obtain version information
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ecm_demo")
except PackageNotFoundError:
    __version__ = "unknown"
