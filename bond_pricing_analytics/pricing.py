"""Bond pricing functions.

This module contains core bond pricing calculations including:
- Present value of cash flows
- Clean and dirty price calculations
- Accrued interest
"""

from typing import List, Tuple
import numpy as np
from datetime import datetime, timedelta


def bond_price(
    cash_flows: List[float],
    discount_rates: List[float],
    time_periods: List[float],
) -> float:
    """Calculate bond price as present value of cash flows.
    
    Args:
        cash_flows: List of cash flow amounts
        discount_rates: List of discount rates for each period
        time_periods: List of time periods (in years) for each cash flow
    
    Returns:
        Float representing the bond price
    
    Raises:
        ValueError: If inputs have mismatched lengths
    """
    if not (len(cash_flows) == len(discount_rates) == len(time_periods)):
        raise ValueError("cash_flows, discount_rates, and time_periods must have the same length")
    
    pv = sum(cf / ((1 + r) ** t) for cf, r, t in zip(cash_flows, discount_rates, time_periods))
    return pv


def clean_price(
    dirty_price: float,
    accrued_interest: float,
) -> float:
    """Calculate clean price from dirty price and accrued interest.
    
    Args:
        dirty_price: The full price including accrued interest
        accrued_interest: The accrued interest amount
    
    Returns:
        Float representing the clean price
    """
    return dirty_price - accrued_interest


def dirty_price(
    clean_price: float,
    accrued_interest: float,
) -> float:
    """Calculate dirty price from clean price and accrued interest.
    
    Args:
        clean_price: The clean price without accrued interest
        accrued_interest: The accrued interest amount
    
    Returns:
        Float representing the dirty price
    """
    return clean_price + accrued_interest


def accrued_interest(
    coupon_rate: float,
    par_value: float,
    coupon_frequency: int,
    days_since_coupon: int,
    days_in_period: int,
) -> float:
    """Calculate accrued interest on a bond.
    
    Args:
        coupon_rate: Annual coupon rate
        par_value: Par/face value of the bond
        coupon_frequency: Number of coupon payments per year (1, 2, or 4)
        days_since_coupon: Days since last coupon payment
        days_in_period: Total days in the coupon period
    
    Returns:
        Float representing accrued interest
    
    Raises:
        ValueError: If coupon_frequency is not in [1, 2, 4]
    """
    if coupon_frequency not in [1, 2, 4]:
        raise ValueError("coupon_frequency must be 1 (annual), 2 (semi-annual), or 4 (quarterly)")
    
    coupon_payment = (coupon_rate * par_value) / coupon_frequency
    return coupon_payment * (days_since_coupon / days_in_period)
