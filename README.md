# Bond Pricing & Analytics Library

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A clean, well-documented open-source implementation of bond pricing, duration, convexity, YTM, bootstrapping and swaps.

## Features

### 💰 Core Pricing
- Present value of bond cash flows
- Clean and dirty price conversions
- Accrued interest calculations

### 📊 Analytics
- **Duration**: Macaulay and Modified Duration
- **Convexity**: Interest rate sensitivity curvature
- **YTM**: Yield to Maturity using Newton-Raphson method
- Key rate durations (coming soon)

### 📈 Yield Curve
- Zero-coupon curve bootstrapping from coupon bonds
- Curve interpolation (linear and cubic spline)
- Forward rate calculations (coming soon)

### 🔄 Swaps
- Fixed-to-floating swap valuation
- Par swap rate calculations
- Cross-currency and basis swaps (coming soon)

## Installation

```bash
pip install bond-pricing-analytics
```

For development:

```bash
git clone https://github.com/Zekeriya-Ui/bond-pricing-analytics.git
cd bond-pricing-analytics
pip install -e ".[dev]"
```

## Quick Start

### Basic Bond Pricing

```python
from bond_pricing_analytics import bond_price

# Semi-annual 5% coupon bond
cash_flows = [5, 5, 105]  # Coupon, coupon, coupon + principal
discount_rates = [0.04, 0.04, 0.04]  # 4% discount rate
time_periods = [0.5, 1.0, 1.5]  # Years

price = bond_price(cash_flows, discount_rates, time_periods)
print(f"Bond Price: ${price:.2f}")  # Bond Price: $109.41
```

### Duration & Convexity

```python
from bond_pricing_analytics import duration, modified_duration, convexity

cash_flows = [5, 5, 105]
discount_rate = 0.05
time_periods = [1, 2, 3]

mac_dur = duration(cash_flows, discount_rate, time_periods)
mod_dur = modified_duration(mac_dur, discount_rate)
conv = convexity(cash_flows, discount_rate, time_periods)

print(f"Macaulay Duration: {mac_dur:.2f} years")
print(f"Modified Duration: {mod_dur:.4f}")
print(f"Convexity: {conv:.2f}")
```

### Yield to Maturity

```python
from bond_pricing_analytics import ytm

cash_flows = [5, 5, 105]
market_price = 95.0
time_periods = [1, 2, 3]

y = ytm(cash_flows, market_price, time_periods)
print(f"YTM: {y*100:.2f}%")  # YTM: 6.84%
```

### Yield Curve Bootstrapping

```python
from bond_pricing_analytics import bootstrap_curve

maturities = [1.0, 2.0, 3.0]
prices = [98.0, 95.0, 92.0]
coupon_rates = [0.03, 0.03, 0.03]

mats, zero_rates = bootstrap_curve(maturities, prices, coupon_rates)
for m, r in zip(mats, zero_rates):
    print(f"Maturity {m}Y: {r*100:.2f}%")
```

### Interest Rate Swaps

```python
from bond_pricing_analytics import swap_value, swap_fixed_rate

discount_factors = [0.99, 0.98, 0.97, 0.96]
floating_rates = [0.025, 0.026, 0.027, 0.028]
fixed_rate = 0.02

# Calculate swap value
fixed_pv, float_pv, swap_val = swap_value(
    discount_factors, [1, 2, 3, 4], fixed_rate, floating_rates
)
print(f"Swap Value: ${swap_val:.2f}")

# Calculate par swap rate
par_rate = swap_fixed_rate(discount_factors, floating_rates)
print(f"Par Swap Rate: {par_rate*100:.2f}%")
```

## Documentation

For detailed API documentation and examples, visit [the full documentation](https://bond-pricing-analytics.readthedocs.io).

## Testing

Run the test suite:

```bash
pytest
```

With coverage:

```bash
pytest --cov=bond_pricing_analytics
```

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Roadmap

- [ ] Forward rate calculations
- [ ] Key rate duration analysis
- [ ] Basis risk modeling
- [ ] CDS pricing
- [ ] MBS pricing
- [ ] Improved numerical stability
- [ ] Performance optimizations
- [ ] Additional documentation and tutorials

## License

MIT License - see [LICENSE](LICENSE) for full details.

## Support

For issues, questions, or suggestions, please [open an issue](https://github.com/Zekeriya-Ui/bond-pricing-analytics/issues).

---

**Disclaimer**: This library is for educational and research purposes. Always validate results independently before using for production trading or risk management.
