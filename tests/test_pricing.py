"""Tests for bond pricing functions."""

import pytest
from bond_pricing_analytics.pricing import (
    bond_price,
    clean_price,
    dirty_price,
    accrued_interest,
)


class TestBondPrice:
    """Tests for bond_price function."""
    
    def test_bond_price_basic(self):
        """Test basic bond price calculation."""
        cash_flows = [5, 5, 105]  # Semi-annual 5% coupon + principal
        discount_rates = [0.04, 0.04, 0.04]
        time_periods = [0.5, 1.0, 1.5]
        
        price = bond_price(cash_flows, discount_rates, time_periods)
        assert price > 0
        assert abs(price - 109.4) < 1  # Par + premium
    
    def test_bond_price_mismatched_inputs(self):
        """Test that mismatched inputs raise ValueError."""
        with pytest.raises(ValueError):
            bond_price([100], [0.05, 0.05], [1.0])


class TestCleanDirtyPrice:
    """Tests for clean and dirty price functions."""
    
    def test_clean_dirty_price_conversion(self):
        """Test conversion between clean and dirty prices."""
        clean = 100.0
        accrued = 2.5
        dirty = dirty_price(clean, accrued)
        assert dirty == 102.5
        
        clean_back = clean_price(dirty, accrued)
        assert clean_back == clean


class TestAccruedInterest:
    """Tests for accrued interest calculation."""
    
    def test_accrued_interest_semi_annual(self):
        """Test accrued interest calculation with semi-annual coupons."""
        # 5% coupon, $100 par, semi-annual, 45 days into 180-day period
        result = accrued_interest(
            coupon_rate=0.05,
            par_value=100.0,
            coupon_frequency=2,
            days_since_coupon=45,
            days_in_period=180,
        )
        expected = 2.5 * (45 / 180)  # 0.625
        assert abs(result - expected) < 0.001
    
    def test_accrued_interest_invalid_frequency(self):
        """Test that invalid frequency raises ValueError."""
        with pytest.raises(ValueError):
            accrued_interest(
                coupon_rate=0.05,
                par_value=100.0,
                coupon_frequency=3,  # Invalid
                days_since_coupon=45,
                days_in_period=180,
            )
