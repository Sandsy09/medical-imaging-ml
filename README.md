# medical-imaging-ml

Machine Learning platform that compares different approaches for medical image classification

## Requirements

- Python 3.11+ (developed against 3.13)
- [uv](https://docs.astral.sh/uv/)

## Development

```bash
uv sync --all-groups --locked
```

Run `uv lock` deliberately after changing dependency declarations, then
review and commit the resulting `uv.lock` update.

### Tasks

Tasks are defined once in `pyproject.toml` under `[tool.poe.tasks]`.

| Command | Description |
| --- | --- |
| `uv run --locked poe check` | Lock drift and everything below, in order |
| `uv run poe lock:check` | Verify `uv.lock` matches declared dependencies |
| `uv run poe lint` | Ruff lint |
| `uv run poe format` | Ruff format |
| `uv run poe typecheck` | mypy |
| `uv run poe test` | pytest |

Run `uv run --locked poe check` before pushing. The outer `--locked` prevents
uv from silently refreshing lock state before the drift check runs.

## Project structure

```text
src/medical_imaging_ml/   Package source
tests/                            Test suite
notebooks/                        Exploratory and reporting notebooks
```

## Working directories

These project-root directories hold local or generated working material. Git
ignores their contents, and nothing in the project creates them -- add each one
when you first need it.

```text
data/raw/         Immutable source data, exactly as received
data/interim/     Partially transformed data
data/processed/   Final datasets ready for modelling
models/           Trained and serialised models
artifacts/        Generated reports, figures, and run outputs
```

Never commit a dataset, a trained model, a generated binary, or a credential --
keep them in the ignored directories above or outside the repository.
## Environment variables

Copy `.env.example` to `.env` and fill in real values:

```bash
cp .env.example .env
```

`.env` is git-ignored. `.env.example` is tracked -- keep every entry in it a
placeholder, never a real value.
## Notebooks

Start JupyterLab from the project root:

```bash
uv run poe notebook
```

Before committing a notebook, clear every execution count and stored output.
Validate all notebooks with:

```bash
uv run --locked poe notebook:check
```

The check executes temporary copies with this project's Python kernel. It is
a correctness gate, not a sandbox: notebook code retains the current user's
filesystem, environment, credential, and network access. Review notebooks as
executable source before running the command.
## Scientific Python

This project includes NumPy, pandas, Matplotlib, and scikit-learn as runtime
dependencies. Their public import names are `numpy`, `pandas`, `matplotlib`,
and `sklearn` respectively.

The generated `tests/test_scientific_python.py` smoke test verifies that the
complete stack remains importable in the locked project environment.

## Repository

<https://github.com/Sandsy09/medical-imaging-ml>

Clone with
`git clone https://github.com/Sandsy09/medical-imaging-ml.git`,
or install this package directly from GitHub:

```bash
uv add git+https://github.com/Sandsy09/medical-imaging-ml
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security issues: see
[SECURITY.md](SECURITY.md) -- do not open a public issue.

## License

See [LICENSE](LICENSE).
