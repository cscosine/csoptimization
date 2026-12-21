# csoptimization

Non-linear optimisation libraries

TODO

<!-- cs-template:begin (this block is owned by cs-project-template: do not edit; the rest of the file is the project's) -->
## Getting started

Requires Python 3.11 or newer, Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
./setup.sh                    # Windows: .\setup.ps1
source .venv/bin/activate     # Windows: .\.venv\Scripts\Activate.ps1
```

`setup.sh` creates `.venv`, installs the project with its development tools and csorchestrator, and installs the
pre-commit hooks. It installs with uv, which is faster than pip and keeps each package once on the disk for all the
projects. Without uv: `./setup.sh --pip` (Windows: `.\setup.ps1 -Pip`).

Another csorchestrator than the pinned one: `./setup.sh --csorchestrator=<tag, branch or folder of a local clone>`
(Windows: `.\setup.ps1 -CsOrchestrator <...>`).

The recipe, `csoptimization_project.py`, says what is built and released. The GitHub workflow is generated from it, by a
pre-commit hook at every commit.

```bash
csorchestrator run            # builds it here
csorchestrator gui            # the same from a window
```

For everything else (part of a build, work on a library, change the recipe, make a release) refer to the csorchestrator
[documentation](https://cscosine.github.io/csorchestrator/) and [README](https://github.com/cscosine/csorchestrator#readme).

Checks and tests:

```bash
pre-commit run --all-files
pytest                        # --run-all: every test, as CI; --run=<marker>: an opt-in group (tests/conftest.py)
```

The shared files (setup, checks, CI, agent rules) come from
[cs-project-template](https://github.com/cscosine/cs-project-template); to bring them to its latest version, on a
branch: `copier update --defaults`.

## Working in VS Code

```bash
./open-code.sh [filter]       # Windows: .\open-code.ps1 [filter]
```

It opens VS Code on a build made by `csorchestrator run`; the filter, a part of its name (`gcc`),
chooses among several. For the first time in a window, the tests and the debugger refer to
[Working in VS Code](https://github.com/cscosine/cs-project-template/blob/main/docs/vscode.md).
<!-- cs-template:end -->

## Overview

**csoptimization** builds the cscosine optimisation C++ libraries from source on Linux, macOS and Windows (`x64` and
`arm64`) and releases them as binary packages. The recipe, [`csoptimization_project.py`](csoptimization_project.py), is
written with csorchestrator's project API; the GitHub workflow
([`.github/workflows/csoptimization.yml`](.github/workflows/csoptimization.yml)) is generated from it.

```bash
csorchestrator --recipe csoptimization_project.py describe         # what each step does
csorchestrator --recipe csoptimization_project.py run              # the variants of this machine
csorchestrator --recipe csoptimization_project.py generate github  # the workflow, after a change of the recipe
```

The version is the one of [`pyproject.toml`](pyproject.toml). The tag `v0.1.0-rc1` builds every variant and
publishes a pre-release; `v0.1.0`, on the same commit, publishes the files of the last candidate as the final release,
nothing built again.

## Libraries

Built from `cscosine/<repo>`, at the ref of the recipe, in the configurations debug, release, relWithDebInfo and
paranoid.

| Repository | What | Needs |
|---|---|---|
| csBlockMatrix | block-structured dense and sparse matrices | csCore (csfoundation), eigen3 |
| csNelson | nonlinear least squares | csBlockMatrix, csCore, eigen3; csLie and csCamera for its samples only |

Their tests need Catch2. What csCore needs comes with it, from its release: fmt, libassert and the others of
third_party_base_libs, and `libomp-dev` for clang on Ubuntu. Both providers are GitHub releases; csfoundation must be
built against the same version of third_party_base_libs as the one the recipe names.

Each has a sample, `sample/` in its repository: in every variant it is built alone on a clean machine, against the
packages just made, and started on another one, before anything is released. Here: `csorchestrator run -p smoke`, after a
`run`. A failure there is a package of the system, or a dependency, that the libraries need and do not declare.
