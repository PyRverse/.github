<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PyRverse/.github/main/assets/logo-dark.svg">
    <img src="https://raw.githubusercontent.com/PyRverse/.github/main/assets/logo-light.svg" alt="PyR" width="110">
  </picture>
</p>

<h1 align="center">PyRverse</h1>
<p align="center"><strong>The R ecosystem, reimagined for Python.</strong></p>
<p align="center">Trusted methods. Native Python. Open science.</p>

We are building a community around native Python implementations of established statistical and scientific methods, with transparent validation against their reference implementations.

### Why PyRverse?

R has decades of mature statistical methodology and influential scientific software. Python is a major environment for computational research, machine learning, and software integration. Some methods remain difficult to use independently in Python; others already have promising implementations that need broader validation or collaboration.

PyRverse aims to help researchers bridge that gap. Our initial focus is computational biology, bioinformatics, biostatistics, statistical genomics, transcriptomics, and single-cell analysis. Proposals from other scientific domains and software ecosystems are welcome.

### What we build

- Native Python implementations of established scientific methods, where feasible.
- Reference-based numerical validation suites and reproducible statistical benchmarks.
- Cross-language interoperability infrastructure when it helps development and validation.
- Clear scientific APIs and documented, machine-readable tooling for researchers, developers, and AI agents.

Our goal is independent Python use without an R runtime where a faithful implementation is feasible. R remains valuable for generating reference results and understanding upstream behavior.

### Our approach

**Identify → Evaluate → Implement → Validate → Maintain**

1. **Identify** a useful method and a concrete research need.
2. **Evaluate** existing Python work, scientific scope, upstream licensing, and feasibility.
3. **Implement** a focused, documented API with tests and recorded provenance.
4. **Validate** against versioned reference outputs, justified tolerances, statistical behavior, and edge cases.
5. **Maintain** reproducible environments, automated checks, documentation, and clear release scope.

### Projects

| Stage | Repository | What is available |
| :--- | :--- | :--- |
| Infrastructure | [incubator](https://github.com/PyRverse/incubator) | Method research, proposal process, and feasibility plans |
| Infrastructure | [parity-benchmarks](https://github.com/PyRverse/parity-benchmarks) | Working array/table comparisons, R/Python example, JSON and Markdown reports |
| Infrastructure | [python-port-template](https://github.com/PyRverse/python-port-template) | Tested packaging, CI, documentation, and reference-comparison scaffold |
| Community | [.github](https://github.com/PyRverse/.github) | Identity assets, contribution standards, and governance |

**Proposed projects:** [sva](https://github.com/PyRverse/incubator/tree/main/proposals/sva), [DEXSeq](https://github.com/PyRverse/incubator/tree/main/proposals/dexseq), [csaw](https://github.com/PyRverse/incubator/tree/main/proposals/csaw), and [satuRn](https://github.com/PyRverse/incubator/tree/main/proposals/saturn). These are research proposals, not implementation commitments. Each includes an audit of existing Python alternatives.

**Active method implementations:** none announced at launch.

**Validated and released scientific packages:** none yet. Infrastructure tests do not establish parity for any proposed method.

### Contribute

Statisticians, computational biologists, R package authors, Python developers, numerical optimization specialists, and open-source maintainers are welcome. Help with method selection, reference tests, algorithms, numerical validation, documentation, benchmark design, code review, or maintenance.

Start with a [proposal](https://github.com/PyRverse/incubator#propose-a-method), pick a [scoped issue](https://github.com/PyRverse/incubator/issues), or join the [discussions](https://github.com/PyRverse/incubator/discussions). Small, evidence-backed contributions are valuable.

### Scientific standards

Scientific correctness comes before convenience. We record versions, seeds, input provenance, reference-generation scripts, numerical tolerances, convergence behavior, and known differences. We evaluate statistical decisions as well as numeric closeness. Validation claims must link to evidence and state their limits; there is no universal tolerance and no blanket claim of exact parity.

### Community

[Contribution guide](https://github.com/PyRverse/.github/blob/main/CONTRIBUTING.md) · [Code of conduct](https://github.com/PyRverse/.github/blob/main/CODE_OF_CONDUCT.md) · [Governance](https://github.com/PyRverse/.github/blob/main/GOVERNANCE.md) · [Proposal process](https://github.com/PyRverse/incubator#propose-a-method) · [Discussions](https://github.com/PyRverse/incubator/discussions) · [Security](https://github.com/PyRverse/.github/blob/main/SECURITY.md)

### Acknowledgment

This work depends on the ideas and sustained effort of original method authors and package maintainers. We credit their work, preserve required notices, cite the original research, and assess licenses before reusing or translating code.

PyRverse is an independent community effort. It is not officially affiliated with the R Foundation, Bioconductor, SciPy, NumPy, scverse, or the maintainers of the methods under consideration.
