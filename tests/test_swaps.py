"""Tests for interest rate swap functions."""

import pytest
from bond_pricing_analytics.swaps import (
    swap_value,
    swap_fixed_rate,
)


class TestSwapValue:
    """Tests for swap_value function."""
    
    def test_swap_value_basic(self):
        """Test basic swap value calculation."""
        discount_factors = [0.99, 0.98, 0.97, 0.96]
        payment_dates = [1, 2, 3, 4]
        fixed_rate = 0.02
        floating_rates = [0.025, 0.026, 0.027, 0.028]
        
        fixed_pv, float_pv, swap_val = swap_value(
            discount_factors,
            payment_dates,
            fixed_rate,
            floating_rates,
            notional=100.0,
        )
        assert fixed_pv > 0
        assert float_pv > 0
        assert isinstance(swap_val, float)
    
    def test_swap_value_mismatched_inputs(self):
        """Test that mismatched inputs raise ValueError."""
        with pytest.raises(ValueError):
            swap_value(
                [0.99, 0.98],
                [1, 2, 3],
                0.02,
                [0.025, 0.026],
            )


class TestSwapFixedRate:
    """Tests for swap_fixed_rate function."""
    
    def test_swap_fixed_rate_basic(self):
        """Test par swap rate calculation."""
        discount_factors = [0.99, 0.98, 0.97, 0.96]
        floating_rates = [0.025, 0.026, 0.027, 0.028]
        
        par_rate = swap_fixed_rate(discount_factors, floating_rates, notional=100.0)
        assert 0 < par_rate < 1
    
    def test_swap_fixed_rate_mismatched_inputs(self):
        """Test that mismatched inputs raise ValueError."""
        with pytest.raises(ValueError):
            swap_fixed_rate(
                [0.99, 0.98],
                [0.025, 0.026, 0.027],
            )
