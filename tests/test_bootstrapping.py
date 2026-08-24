"""Tests for yield curve bootstrapping."""

import pytest
from bond_pricing_analytics.bootstrapping import (
    bootstrap_curve,
    interpolate_zero_curve,
)


class TestBootstrapCurve:
    """Tests for bootstrap_curve function."""
    
    def test_bootstrap_curve_basic(self):
        """Test basic curve bootstrapping."""
        maturities = [1.0, 2.0, 3.0]
        prices = [98.0, 95.0, 92.0]
        coupon_rates = [0.03, 0.03, 0.03]
        
        mats, rates = bootstrap_curve(maturities, prices, coupon_rates)
        assert len(mats) == 3
        assert len(rates) == 3
        assert all(r > 0 for r in rates)  # All rates should be positive
    
    def test_bootstrap_curve_mismatched_inputs(self):
        """Test that mismatched inputs raise ValueError."""
        with pytest.raises(ValueError):
            bootstrap_curve(
                [1.0, 2.0],
                [100.0],
                [0.05],
            )
    
    def test_bootstrap_curve_invalid_frequency(self):
        """Test that invalid frequency raises ValueError."""
        with pytest.raises(ValueError):
            bootstrap_curve(
                [1.0],
                [100.0],
                [0.05],
                coupon_frequency=5,  # Invalid
            )


class TestInterpolateZeroCurve:
    """Tests for zero curve interpolation."""
    
    def test_interpolate_linear(self):
        """Test linear interpolation of zero curve."""
        maturities = [1.0, 2.0, 3.0]
        rates = [0.02, 0.025, 0.03]
        
        interp_func = interpolate_zero_curve(maturities, rates, method="linear")
        # Test at known points
        assert abs(interp_func(1.0) - 0.02) < 0.001
        assert abs(interp_func(2.0) - 0.025) < 0.001
    
    def test_interpolate_invalid_method(self):
        """Test that invalid method raises ValueError."""
        with pytest.raises(ValueError):
            interpolate_zero_curve(
                [1.0, 2.0],
                [0.02, 0.03],
                method="invalid",
            )
