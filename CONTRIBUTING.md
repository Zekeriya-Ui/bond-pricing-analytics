# Contributing to Bond Pricing & Analytics Library

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/bond-pricing-analytics.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -e ".[dev]"`

## Development Workflow

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Run tests: `pytest`
4. Run linters: `black . && isort . && flake8 bond_pricing_analytics tests`
5. Commit with a clear message: `git commit -m "Add feature: description"`
6. Push and create a Pull Request

## Testing

- Write tests for new features in the `tests/` directory
- Aim for >80% code coverage
- Run tests locally before submitting PR: `pytest --cov=bond_pricing_analytics`

## Code Style

- Follow PEP 8
- Use type hints for all functions
- Document functions with docstrings
- Line length: 88 characters (Black default)

## Pull Request Process

1. Update documentation if needed
2. Add tests for new functionality
3. Ensure all tests pass
4. Update CHANGELOG.md with your changes
5. Submit PR with clear description of changes

## Areas for Contribution

- [ ] Forward rate calculations
- [ ] Key rate duration analysis
- [ ] Cross-currency swap support
- [ ] Basis swap pricing
- [ ] Improved numerical methods
- [ ] Performance optimizations
- [ ] Documentation and examples
- [ ] Additional test coverage

## Questions?

Feel free to open an issue for discussions or questions!
