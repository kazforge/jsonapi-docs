# Contributing

## Set up

Use Python 3.14 on Linux x86-64 and sign in to the GitHub CLI (`gh auth login`). From the repository root, install the pinned [dependencies](requirements.txt) in a virtual environment:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary :all: --require-hashes -r requirements.txt
```

## Check your change

Assemble the released guides before building or serving the preview:

```sh
GH_TOKEN="$(gh auth token)" python scripts/assemble_docs.py
mkdocs build --strict -f build/mkdocs.yml
mkdocs serve -f build/mkdocs.yml
```

Edit the homepage in [`docs/index.md`](docs/index.md), not in `build/docs/`. Assembly fills in the Core and Spring version placeholders in the generated copy.

For assembler changes, run `python -m unittest discover -s tests -v`.

For navigation or layout changes, check the affected links and assets in the preview.

## Open a pull request

Target `main`. Keep the change focused and say what you checked. Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/#specification) for PR titles and commit messages.
