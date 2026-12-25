# Applied Curiosity

[Read the library](https://guykisel.github.io/knowledge/) · [Browse the Markdown](docs/index.md) · [Sources and limits](docs/sources.md)

Guy Kisel’s independent collection of practical connections across disciplines. The articles are AI-generated drafts. Corrections with a source, a counterexample or a clearer explanation are welcome. See [how entries are selected](docs/about.md).

## Check a change

Use Python 3.12 or 3.13 in an isolated virtual environment. Run from the repository root:

```text
python -m pip install --require-hashes --only-binary=:all: -r requirements.txt
rumdl check docs README.md AGENTS.md
typos docs README.md AGENTS.md
python tools/check.py sources
zensical build --clean --strict
python tools/check.py site
```

Only a successful build of main can deploy the checked site. Page sources live in `docs/`. No account or data collection is required by the articles.

## Credits

Original editorial material © 2026 Guy Kisel and contributors. References retain their own terms. The build configuration, dependency pins and workflow adapt [Game Production Engineering](https://github.com/guykisel/game-production-engineering/tree/343dc26bc883d0716ed9bd9647362d2a1a21acb9) under its [MIT tooling license](TOOLING-LICENSE.txt). The site uses [Zensical](https://zensical.org/). No endorsement by any employer, project or cited author is implied.
