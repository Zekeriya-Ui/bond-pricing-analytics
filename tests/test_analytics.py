"""Tests for bond analytics functions."""

import pytest
from bond_pricing_analytics.analytics import (
    duration,
    modified_duration,
    convexity,
    ytm,
)


class TestDuration:
    """Tests for duration calculations."""
    
    def test_duration_basic(self):
        """Test basic duration calculation."""
        cash_flows = [5, 5, 105]
        discount_rate = 0.05
        time_periods = [1, 2, 3]
        
        dur = duration(cash_flows, discount_rate, time_periods)
        assert dur > 0
        assert dur <= 3  # Cannot exceed maturity
    
    def test_duration_mismatched_inputs(self):
        """Test that mismatched inputs raise ValueError."""
        with pytest.raises(ValueError):
            duration([100], 0.05, [1, 2])
    
    def test_duration_zero_price(self):
        """Test that zero price raises ValueError."""
        with pytest.raises(ValueError):
            duration([0, 0, 0], 0.05, [1, 2, 3])


class TestModifiedDuration:
    """Tests for modified duration."""
    
    def test_modified_duration_basic(self):
        """Test modified duration calculation."""
        mac_dur = 3.0
        ytield = 0.05
        
        mod_dur = modified_duration(mac_dur, ytield)
        expected = 3.0 / 1.05
        assert abs(mod_dur - expected) < 0.001


class TestConvexity:
    """Tests for convexity calculations."""
    
    def test_convexity_basic(self):
        """Test basic convexity calculation."""
        cash_flows = [5, 5, 105]
        discount_rate = 0.05
        time_periods = [1, 2, 3]
        
        conv = convexity(cash_flows, discount_rate, time_periods)
        assert conv > 0


class TestYTM:
    """Tests for yield to maturity calculations."""
    
    def test_ytm_basic(self):
        """Test basic YTM calculation."""
        cash_flows = [5, 5, 105]
        bond_price_val = 95.0
        time_periods = [1, 2, 3]
        
        y = ytm(cash_flows, bond_price_val, time_periods)
        assert 0 < y < 1  # Reasonable yield range
    
    def test_ytm_par_bond(self):
        """Test YTM for par bond (should equal coupon rate)."""
        coupon_rate = 0.05
        cash_flows = [5, 5, 105]
        bond_price_val = 100.0  # Par
        time_periods = [1, 2, 3]
        
        y = ytm(cash_flows, bond_price_val, time_periods)
        assert abs(y - coupon_rate) < 0.01
