# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2024-08-24

### Added
- Initial project structure and setup
- Core bond pricing functions
  - `bond_price()` - Present value of cash flows
  - `clean_price()` and `dirty_price()` - Price conversions
  - `accrued_interest()` - Accrued interest calculation
- Bond analytics functions
  - `duration()` and `modified_duration()` - Duration calculations
  - `convexity()` - Convexity calculation
  - `ytm()` - Yield to maturity via Newton-Raphson method
- Yield curve bootstrapping
  - `bootstrap_curve()` - Zero-coupon curve bootstrapping
  - `interpolate_zero_curve()` - Curve interpolation
- Interest rate swap functions
  - `swap_value()` - Swap valuation
  - `swap_fixed_rate()` - Par swap rate calculation
- Comprehensive test suite
- Documentation and examples
- MIT License
