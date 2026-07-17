# Contributing to B.Y. Pharma

Thank you for your interest in contributing to B.Y. Pharma. This project is built around the idea of transparent, reproducible biopharma analytics, and community contributions are essential to making it better.

## How to Contribute

### Reporting Issues

- Check the [existing issues](https://github.com/bryantyugenius/B.Y.-Pharma/issues) first to avoid duplicates.
- Open a new issue with a clear title and description.
- Include steps to reproduce, expected behavior, and actual behavior for bugs.
- Include your Python version and operating system.

### Suggesting Features

- Open an issue with the label `enhancement`.
- Describe the use case and why the feature matters for biopharma BD analytics.
- If possible, sketch the proposed API or workflow.

### Contributing Code

1. Fork the repository.
2. Create a branch for your change: `git checkout -b feature/your-feature-name`.
3. Make your changes with clear, focused commits.
4. Add or update tests in `tests/`.
5. Run the test suite: `pytest`.
6. Update documentation if your change affects user-facing behavior.
7. Open a pull request with a clear description of the change and the problem it solves.

### Development Setup

```bash
git clone https://github.com/bryantyugenius/B.Y.-Pharma.git
cd B.Y.-Pharma
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code.
- Use type hints where appropriate.
- Keep functions focused and modular.
- Write docstrings for public functions and classes.

### Adding New Data Sources

If you want to add a new data source (e.g., EMA, TGA, or another exchange):

- Add a crawler in `pharmover/crawlers/`.
- Implement a corresponding parser in `pharmover/parsers/` if needed.
- Document the API, rate limits, and data licensing terms.
- Add tests and example usage.

### Adding Deals to the Knowledge Base

The structured deal database (`data/trade_deals.csv`) grows through contributions. To add a deal:

- Source the deal from a public SEC 8-K exhibit, press release, or exchange filing.
- Extract the fields defined in `schema/trade_deal.json`.
- Cite the source URL and filing date.
- Open a pull request with the added row(s).

## License

By contributing to B.Y. Pharma, you agree that your contributions will be licensed under the [MIT License](./LICENSE).

## Questions?

Open an issue or reach out via GitHub Discussions.

---

*We especially welcome contributions from biopharma BD professionals, pharmacoeconomists, and computational biologists who can help validate and extend the domain logic.*
