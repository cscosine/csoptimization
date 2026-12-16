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

csorchestrator, with its GUI and TUI: `setup.sh` installs the pinned version (v1.0.0-rc1). Another one:
`./setup.sh --csorchestrator=<tag or branch>`; a local clone, editable: `./setup.sh --csorchestrator=../csorchestrator`
(Windows: `.\setup.ps1 -CsOrchestrator <...>`).

The recipe, `csoptimization_project.py`, says what is built and released. It runs here, and the GitHub workflow is
generated from it (a pre-commit hook does it at every commit):

```bash
csorchestrator --recipe csoptimization_project.py describe         # its steps and profiles
csorchestrator --recipe csoptimization_project.py run              # the variants of this machine (--variant gcc: one compiler)
csorchestrator --recipe csoptimization_project.py gui              # the same from a window (tui: in the terminal)
csorchestrator --recipe csoptimization_project.py generate github  # the workflow, after a change of the recipe
```

In VS Code, "Tasks: Run Task": check out everything, check out and build, build, open the GUI.

Generated files, never edited by hand:

| Path | Made by | |
|---|---|---|
| `.github/workflows/csoptimization.yml` | `generate github` | Edit the recipe, then regenerate |
| `.github/workflows/csoptimization-retry.yml` | the same command | Runs again the jobs GitHub had no runner for |
| `_csw/` *(git-ignored)* | a local run | Sources, builds, installs, releases; `csorchestrator --recipe csoptimization_project.py clean all` deletes it |

Checks and tests:

```bash
pre-commit run --all-files
pytest                        # --run-all: every test, as CI; --run=<marker>: an opt-in group (tests/conftest.py)
```

The shared files (setup, checks, CI, agent rules) come from
[cs-project-template](https://github.com/cscosine/cs-project-template); to bring them to its latest version, on a
branch: `copier update --defaults`.

## Working in VS Code

`./open-code.sh [filter]` (Windows: `.\open-code.ps1 [filter]`) opens VS Code with the venv active. When the project has
C++ sources of its own (a `CMakeLists.txt` and a `csCMakeProjectSetup.json`), it attaches the window to one of their
builds, made by a local run of the recipe (`csorchestrator --recipe csoptimization_project.py run`); before the first build it opens a
Python-only window. Without C++ sources it opens the folder.
The filter is a part of the build folder name or of the compiler (`gcc`, `clang`, `msvc`, `clang-cl`),
needed when there are several builds.

The script writes a **workspace file** for the chosen build, `<build>/csoptimization.code-workspace`, and opens it
(not the folder): it holds the build's settings (build folder, configurations, IntelliSense, debugger). The window title
shows `csoptimization - <build>`. To come back: run the script again, or File > Open Recent and pick that
workspace. Opening the folder itself (`code .`) gives a window without the build: CMake Tools would ask for a kit and
configure a new build of its own. Each build has its own workspace file and window, so gcc and clang can be open side
by side. The builds are found from the csCMake layout of `csCMakeProjectSetup.json`; CMake is the one that made the
build (its path is in the build's `CMakeCache.txt`).

Needs VS Code with its `code` command on the PATH (the Linux packages and the Windows installer add it; otherwise the
script says which file to open by hand) and, on Linux, gdb to debug.

The first time in a window (VS Code remembers it):

1. CMake Tools asks "Select a kit": pick **`[Unspecified]`**, the build keeps its own compiler. CMake Tools then
   configures (Output, CMake).
2. Linux: clangd asks to install itself, or to disable the other IntelliSense: yes. Windows (Visual Studio builds):
   nothing to do, IntelliSense comes from CMake Tools.

Every day:

- The configuration (those of the build) and Build (F7): the status bar.
- Tests: the Testing view (Catch2: one entry per test case), run or debug one.
- The launch target (status bar): Run and Debug, "Debug the launch target" (F5, it builds first); with Catch2 also
  "Debug the launch target (Catch2 test spec)" (a test name or a `[tag]`).
- Install (for the next libraries, the deployments): command palette, "CMake: Install".
<!-- cs-template:end -->

## Overview

**csoptimization** builds the cscosine optimisation C++ libraries from source on Linux, macOS and Windows (`x64` and
`arm64`) and releases them as binary packages. The recipe, [`csoptimization_project.py`](csoptimization_project.py), is
written with csorchestrator 1.0's project API; the GitHub workflow
([`.github/workflows/csoptimization.yml`](.github/workflows/csoptimization.yml)) is generated from it.

```bash
csorchestrator --recipe csoptimization_project.py describe         # what each step does
csorchestrator --recipe csoptimization_project.py run              # the variants of this machine
csorchestrator --recipe csoptimization_project.py generate github  # the workflow, after a change of the recipe
```

The version is the one of [`pyproject.toml`](pyproject.toml). The tag `v0.3.0-rc1` builds every variant and
publishes a pre-release; `v0.3.0`, on the same commit, publishes the files of the last candidate as the final release,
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
