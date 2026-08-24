# Bond Pricing & Analytics Library

## Overview

A clean open-source implementation of bond pricing, duration, convexity, YTM, bootstrapping and swaps.

## Features

### Core Pricing
- Bond price calculation via present value of cash flows
- Clean and dirty price conversions
- Accrued interest calculations

### Analytics
- Macaulay and Modified Duration
- Convexity calculations
- Yield to Maturity (YTM) via numerical methods
- Key rate durations (coming soon)

### Yield Curve
- Zero-coupon curve bootstrapping
- Curve interpolation (linear and cubic)
- Forward rate calculations (coming soon)

### Swaps
- Fixed-to-floating swap valuation
- Par swap rate calculations
- Basis swap support (coming soon)

## Installation

```bash
pip install bond-pricing-analytics
```

## Quick Start

### Bond Pricing

```python
from bond_pricing_analytics import bond_price

# Calculate bond price
cash_flows = [5, 5, 105]  # Semi-annual 5% coupon + principal
discount_rates = [0.04, 0.04, 0.04]
time_periods = [0.5, 1.0, 1.5]

price = bond_price(cash_flows, discount_rates, time_periods)
print(f"Bond Price: ${price:.2f}")
```

### Duration and Convexity

```python
from bond_pricing_analytics import duration, modified_duration, convexity

cash_flows = [5, 5, 105]
discount_rate = 0.05
time_periods = [1, 2, 3]

mac_dur = duration(cash_flows, discount_rate, time_periods)
mod_dur = modified_duration(mac_dur, discount_rate)
conv = convexity(cash_flows, discount_rate, time_periods)

print(f"Macaulay Duration: {mac_dur:.2f} years")
print(f"Modified Duration: {mod_dur:.2f}")
print(f"Convexity: {conv:.2f}")
```

### Yield to Maturity

```python
from bond_pricing_analytics import ytm

cash_flows = [5, 5, 105]
bond_price = 95.0
time_periods = [1, 2, 3]

y = ytm(cash_flows, bond_price, time_periods)
print(f"YTM: {y*100:.2f}%")
```

## Documentation

For detailed documentation, visit the [full docs](https://bond-pricing-analytics.readthedocs.io).

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.
