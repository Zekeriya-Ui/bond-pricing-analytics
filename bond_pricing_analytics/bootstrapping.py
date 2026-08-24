"""Yield curve bootstrapping functions.

This module contains functions for bootstrapping zero-coupon yield curves
from market prices of coupon-bearing bonds.
"""

from typing import List, Tuple, Dict
import numpy as np
from scipy.interpolate import interp1d


def bootstrap_curve(
    maturities: List[float],
    prices: List[float],
    coupon_rates: List[float],
    coupon_frequency: int = 2,
    par_value: float = 100.0,
) -> Tuple[List[float], List[float]]:
    """Bootstrap zero-coupon yield curve from coupon bond prices.
    
    Uses the iterative bootstrapping method to extract zero-coupon rates
    from market prices of coupon-bearing bonds.
    
    Args:
        maturities: List of bond maturities in years
        prices: List of bond prices (dirty prices)
        coupon_rates: List of annual coupon rates (as decimals)
        coupon_frequency: Coupon payment frequency per year (1, 2, or 4)
        par_value: Par value of bonds (default 100)
    
    Returns:
        Tuple of (maturities, zero_rates) representing the bootstrapped curve
    
    Raises:
        ValueError: If inputs have mismatched lengths or invalid parameters
    """
    if not (len(maturities) == len(prices) == len(coupon_rates)):
        raise ValueError("maturities, prices, and coupon_rates must have the same length")
    
    if coupon_frequency not in [1, 2, 4]:
        raise ValueError("coupon_frequency must be 1, 2, or 4")
    
    # Sort by maturity
    sorted_indices = np.argsort(maturities)
    sorted_maturities = [maturities[i] for i in sorted_indices]
    sorted_prices = [prices[i] for i in sorted_indices]
    sorted_coupons = [coupon_rates[i] for i in sorted_indices]
    
    zero_rates = []
    
    for i, (maturity, price, coupon_rate) in enumerate(zip(sorted_maturities, sorted_prices, sorted_coupons)):
        # Generate coupon payment dates
        periods_per_year = coupon_frequency
        total_periods = int(maturity * periods_per_year)
        coupon_dates = [t / periods_per_year for t in range(1, total_periods + 1)]
        coupon_payment = (coupon_rate * par_value) / periods_per_year
        
        # Build cash flow
        cash_flows = [coupon_payment] * len(coupon_dates)
        cash_flows[-1] += par_value  # Add principal at maturity
        
        # PV of coupons before maturity using previously calculated zero rates
        pv_coupons = 0.0
        for j, cf_date in enumerate(coupon_dates[:-1]):
            # Interpolate zero rate if needed
            if cf_date <= sorted_maturities[i-1] if i > 0 else True:
                # Use previously calculated rate or interpolate
                if j < len(zero_rates):
                    zero_rate = zero_rates[j] if j < len(zero_rates) else zero_rates[-1]
                    pv_coupons += cash_flows[j] / ((1 + zero_rate) ** cf_date)
        
        # Solve for the zero rate at maturity
        # Price = sum of PV of all coupons + PV of principal
        # We already have PV of earlier coupons, solve for maturity rate
        final_cf = cash_flows[-1]
        remaining_pv = price - pv_coupons
        
        if remaining_pv <= 0:
            raise ValueError(f"Cannot bootstrap: remaining PV is non-positive at maturity {maturity}")
        
        # Solve: remaining_pv = final_cf / (1 + z)^maturity
        z_rate = (final_cf / remaining_pv) ** (1 / maturity) - 1
        zero_rates.append(z_rate)
    
    return sorted_maturities, zero_rates


def interpolate_zero_curve(
    maturities: List[float],
    zero_rates: List[float],
    method: str = "linear",
) -> callable:
    """Create an interpolation function for the zero-coupon curve.
    
    Args:
        maturities: List of maturities where zero rates are known
        zero_rates: List of zero-coupon rates
        method: Interpolation method ('linear', 'cubic')
    
    Returns:
        Callable function that returns zero rate for any maturity
    
    Raises:
        ValueError: If method is not supported
    """
    if method not in ["linear", "cubic"]:
        raise ValueError("method must be 'linear' or 'cubic'")
    
    kind = method if method in ["linear"] else "cubic"
    return interp1d(maturities, zero_rates, kind=kind, fill_value="extrapolate")
