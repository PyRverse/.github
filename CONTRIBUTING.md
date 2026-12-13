# Contributing to PyRverse

We welcome contributions from researchers, R package authors, Python developers, and maintainers across disciplines. Read our [code of conduct](https://github.com/PyRverse/.github/blob/main/CODE_OF_CONDUCT.md) and start with a small, reviewable contribution.

## Propose a method

Use the [incubator](https://github.com/PyRverse/incubator) and its proposal template. A proposal is research, not a promise to ship. Identify the research use case, original package and method papers, target functions, expected users, and the evidence needed to justify a port. Early candidates stay in `incubator/proposals/`; a separate repository is appropriate when real implementation work begins and maintainers accept responsibility.

Search PyPI, upstream documentation, scientific publications, and relevant repositories for existing Python implementations. Compare function coverage, maintenance, licenses, statistical assumptions, and published validation. Link the search evidence and date. A different algorithm addressing the same task is an alternative, not necessarily a faithful replacement. Prefer collaboration over duplicating mature work.

## Attribution, licensing, and provenance

Record original authors, package maintainers, upstream URLs, exact versions or commits, citations, license expressions, and dependency licenses in `PROVENANCE.md` before implementation. Read the actual license files and notices for the version used. Copying or translating code can carry license obligations; a language change does not remove them. Keep required copyright and attribution notices with reused material, including test fixtures and datasets.

Do not assume a template's MIT license is suitable for a future port. Document the proposed distribution license and how it meets upstream requirements before merging reused code. If uncertain, pause that reuse and seek qualified review. For an independent or clean-room approach, document the specifications consulted, what source was accessed, who implemented and reviewed it, and the actual process followed. Do not label work clean-room without evidence. Our provenance worksheet is in the [project template](https://github.com/PyRverse/python-port-template).

## Reference outputs and numerical validation

1. Define the exact scientific behavior and input/output conventions before coding. Include orientation, indexing, units, factor levels, normalization, random state, and missing values.
2. Generate reference outputs in R with committed scripts. Record R/package versions, platform, seed, relevant BLAS/LAPACK details, input hashes, output hashes, and `sessionInfo()` or equivalent. Keep small synthetic or openly licensed fixtures in Git; link and document larger data retrieval separately. Never commit private research data.
3. Define tolerances per output and method, with scientific justification. State which value is the reference in relative-error calculations. Test near zero, extreme scales, NaNs, infinities, constants, empty inputs, rank deficiency, and boundary conditions. Do not hide unexpected failures with broad tolerances or blanket missing-value equality.
4. Compare intermediate quantities and final outputs. For inferential methods, evaluate p-values, adjusted p-values, effect sizes, confidence intervals, ranking, test decisions, model convergence, and failure/warning behavior. Numeric proximity alone does not establish scientific validity.
5. Report all tested cases, differences, excluded cases, and environment details. Link machine-readable reports and a concise human summary. Distinguish observed agreement in a test set from general equivalence.

See [parity-benchmarks](https://github.com/PyRverse/parity-benchmarks) for a working comparison scaffold. R may be used to build reference fixtures without becoming a runtime dependency of a native Python package.

## Development and review

Start with the [package roadmap](https://github.com/PyRverse/incubator/issues/3). Comment on an open issue to coordinate before coding. If the work is new, open an issue describing the expected behavior and how to verify it. Follow SECURITY.md for private reports.

Fork the repository and work on a topic branch. Submit one focused pull request per issue against the relevant repository’s default branch. Put `Closes #123` in its description with the actual issue number. Use `Refs #123` for partial progress. Explain how each acceptance criterion was checked and identify remaining limitations.

Request review from Yaoxiang Li when ready. If you cannot select a reviewer, ask in a PR comment. Address feedback, rerun checks and request another review after revisions. Wait for maintainer approval and merge. Leave the issue open so GitHub can close it when the linked PR merges.

Follow each repository's development instructions. Use isolated environments, Python 3.11+ initially unless compatibility requirements justify another target, type hints, pytest, and Ruff. Add tests that exercise behavior and failure modes; avoid tests that simply repeat the implementation. Keep continuous integration light, reproducible, and free of secrets or private inputs. Changes to validation logic need failure-case tests as well as passing cases.

Open a focused pull request explaining the problem, approach, upstream provenance, validation performed, and limitations. Scientific behavior changes need appropriate domain review; maintainers should seek independent review when practical. Do not present unreviewed results as established parity. Reviewers assess correctness, licensing, API clarity, maintainability, and reproducibility. Record significant technical decisions publicly, including unresolved disagreements.

Documentation contributions are welcome without code changes. Include runnable examples, input assumptions, citations, limitations, and clear installation steps. Explain the behavior in plain language. AI-assisted contributions follow the same standards: contributors are responsible for verifying code, citations, provenance, and test results, and must never send private data or credentials to public tools.

For support, use [SUPPORT.md](https://github.com/PyRverse/.github/blob/main/SUPPORT.md). Report security concerns through [SECURITY.md](https://github.com/PyRverse/.github/blob/main/SECURITY.md), without public exploit details.
