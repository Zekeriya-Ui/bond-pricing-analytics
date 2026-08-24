"""Bond Pricing & Analytics Library

A clean open-source implementation of bond pricing, duration, convexity,
YTM, bootstrapping and swaps.
"""

__version__ = "0.1.0"
__author__ = "Zekeriya-Ui"
__license__ = "MIT"

from .pricing import (
    bond_price,
    clean_price,
    dirty_price,
)
from .analytics import (
    duration,
    modified_duration,
    convexity,
    ytm,
)
from .bootstrapping import (
    bootstrap_curve,
)

__all__ = [
    "bond_price",
    "clean_price",
    "dirty_price",
    "duration",
    "modified_duration",
    "convexity",
    "ytm",
    "bootstrap_curve",
]
