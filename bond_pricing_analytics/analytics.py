"""Bond analytics functions.

This module contains bond analytics calculations including:
- Duration and modified duration
- Convexity
- Yield to maturity (YTM)
- Key rate durations
"""

from typing import List, Tuple
import numpy as np
from scipy.optimize import newton


def duration(
    cash_flows: List[float],
    discount_rate: float,
    time_periods: List[float],
) -> float:
    """Calculate Macaulay duration of a bond.
    
    Duration is the weighted average time to receive cash flows.
    
    Args:
        cash_flows: List of cash flow amounts
        discount_rate: Discount rate (yield) to use
        time_periods: List of time periods (in years) for each cash flow
    
    Returns:
        Float representing Macaulay duration in years
    
    Raises:
        ValueError: If inputs have mismatched lengths
    """
    if not (len(cash_flows) == len(time_periods)):
        raise ValueError("cash_flows and time_periods must have the same length")
    
    pv_cf = [cf / ((1 + discount_rate) ** t) for cf, t in zip(cash_flows, time_periods)]
    bond_price = sum(pv_cf)
    
    if bond_price <= 0:
        raise ValueError("Bond price must be positive")
    
    weighted_cf = sum(t * pv for t, pv in zip(time_periods, pv_cf))
    return weighted_cf / bond_price


def modified_duration(
    macaulay_duration: float,
    discount_rate: float,
) -> float:
    """Calculate modified duration from Macaulay duration.
    
    Modified duration measures the percentage change in bond price for a 1% change in yield.
    
    Args:
        macaulay_duration: Macaulay duration in years
        discount_rate: Discount rate (yield)
    
    Returns:
        Float representing modified duration
    """
    return macaulay_duration / (1 + discount_rate)


def convexity(
    cash_flows: List[float],
    discount_rate: float,
    time_periods: List[float],
) -> float:
    """Calculate bond convexity.
    
    Convexity measures the curvature in the relationship between bond prices and yields.
    
    Args:
        cash_flows: List of cash flow amounts
        discount_rate: Discount rate (yield) to use
        time_periods: List of time periods (in years) for each cash flow
    
    Returns:
        Float representing convexity
    
    Raises:
        ValueError: If inputs have mismatched lengths
    """
    if not (len(cash_flows) == len(time_periods)):
        raise ValueError("cash_flows and time_periods must have the same length")
    
    pv_cf = [cf / ((1 + discount_rate) ** t) for cf, t in zip(cash_flows, time_periods)]
    bond_price = sum(pv_cf)
    
    if bond_price <= 0:
        raise ValueError("Bond price must be positive")
    
    weighted_cf = sum(t * (t + 1) * pv for t, pv in zip(time_periods, pv_cf))
    return weighted_cf / (bond_price * (1 + discount_rate) ** 2)


def ytm(
    cash_flows: List[float],
    bond_price: float,
    time_periods: List[float],
    initial_guess: float = 0.05,
) -> float:
    """Calculate yield to maturity (YTM) of a bond.
    
    YTM is the discount rate that makes the present value of cash flows equal to the bond price.
    Uses Newton-Raphson method for numerical solution.
    
    Args:
        cash_flows: List of cash flow amounts
        bond_price: Current market price of the bond
        time_periods: List of time periods (in years) for each cash flow
        initial_guess: Initial guess for YTM (default 0.05 or 5%)
    
    Returns:
        Float representing the yield to maturity
    
    Raises:
        ValueError: If inputs have mismatched lengths or bond_price is negative
    """
    if not (len(cash_flows) == len(time_periods)):
        raise ValueError("cash_flows and time_periods must have the same length")
    
    if bond_price < 0:
        raise ValueError("Bond price must be non-negative")
    
    def pv_difference(y):
        """Function to find root of: PV(y) - market price"""
        return sum(cf / ((1 + y) ** t) for cf, t in zip(cash_flows, time_periods)) - bond_price
    
    def pv_derivative(y):
        """Derivative of PV with respect to yield"""
        return sum(-t * cf / ((1 + y) ** (t + 1)) for cf, t in zip(cash_flows, time_periods))
    
    try:
        ytm_value = newton(pv_difference, initial_guess, fprime=pv_derivative)
        return ytm_value
    except RuntimeError:
        raise ValueError("Failed to converge to YTM solution")
