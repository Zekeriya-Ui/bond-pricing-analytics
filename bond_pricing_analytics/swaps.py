"""Interest rate swap pricing and valuation functions.

This module contains functions for pricing and valuing interest rate swaps,
including fixed-to-floating swaps and cross-currency swaps.
"""

from typing import List, Tuple
import numpy as np


def swap_value(
    discount_factors: List[float],
    payment_dates: List[float],
    fixed_rate: float,
    floating_rates: List[float],
    notional: float = 1.0,
) -> Tuple[float, float, float]:
    """Calculate the value of a fixed-to-floating interest rate swap.
    
    Args:
        discount_factors: List of discount factors for each payment date
        payment_dates: List of payment dates (in years)
        fixed_rate: Fixed rate of the swap
        floating_rates: List of floating rates for each period
        notional: Notional principal amount
    
    Returns:
        Tuple of (fixed_leg_pv, floating_leg_pv, swap_value)
        where swap_value = floating_leg_pv - fixed_leg_pv
    
    Raises:
        ValueError: If inputs have mismatched lengths
    """
    if not (len(discount_factors) == len(payment_dates) == len(floating_rates)):
        raise ValueError("discount_factors, payment_dates, and floating_rates must have the same length")
    
    # Calculate fixed leg PV
    fixed_leg_pv = sum(
        fixed_rate * notional * df
        for df in discount_factors
    )
    
    # Calculate floating leg PV
    floating_leg_pv = sum(
        rate * notional * df
        for rate, df in zip(floating_rates, discount_factors)
    )
    
    # Swap value from fixed receiver perspective
    swap_value = floating_leg_pv - fixed_leg_pv
    
    return fixed_leg_pv, floating_leg_pv, swap_value


def swap_fixed_rate(
    discount_factors: List[float],
    floating_rates: List[float],
    notional: float = 1.0,
) -> float:
    """Calculate the par swap rate (fixed rate that makes swap value = 0).
    
    Args:
        discount_factors: List of discount factors for each payment date
        floating_rates: List of floating rates for each period
        notional: Notional principal amount
    
    Returns:
        Float representing the par fixed rate
    
    Raises:
        ValueError: If inputs are invalid
    """
    if not discount_factors or not floating_rates:
        raise ValueError("discount_factors and floating_rates cannot be empty")
    
    if len(discount_factors) != len(floating_rates):
        raise ValueError("discount_factors and floating_rates must have the same length")
    
    # Par swap rate = sum(floating_leg) / sum(discount_factors)
    floating_leg_sum = sum(
        rate * notional * df
        for rate, df in zip(floating_rates, discount_factors)
    )
    
    discount_factor_sum = sum(discount_factors)
    
    if discount_factor_sum == 0:
        raise ValueError("Sum of discount factors cannot be zero")
    
    return floating_leg_sum / (notional * discount_factor_sum)
