# AGENTS.md

<!-- cs-template:begin (this block is owned by cs-project-template: do not edit; the rest of the file is the project's) -->
Entry point for coding agents (and people) working in csoptimization. The rules of every cscosine repository are
in [.claude/cscosine-rules.md](.claude/cscosine-rules.md): read them first. What is specific to this repository
follows this block.

Commands:

- Setup: `./setup.sh` (Windows: `.\setup.ps1`), then `source .venv/bin/activate` (the pre-commit hooks run in it).
- Checks: `pre-commit run --all-files`; tests: `pytest` (`--run-all`: every test, as CI).
- Recipe, `csoptimization_project.py`: `csorchestrator run` builds it here. Everything else: the skill `csorchestrator-usage`
  (plugin `csorchestrator`) and <https://cscosine.github.io/csorchestrator/>.

Who owns which file (template: [cs-project-template](https://github.com/cscosine/cs-project-template); change it
there, then `copier update --defaults`; never edit its parts here):

- Template: `setup.sh`, `setup.ps1`, `open-code.sh`, `open-code.ps1`, `conftest.py`, `.clang-format`,
  `.vscode/`, `.github/` (the workflows: `checks.yml` only), `CLAUDE.md`, `.claude/cscosine-rules.md`, `.claude/settings.json`,
  `LICENSE`.
- Template and project: `pyproject.toml` (template tables between the `template` markers), `.pre-commit-config.yaml` (project hooks
  between the `project: begin` / `project: end` markers), `.gitignore`, `.gitattributes` (project lines after
  `--- project ---`), `README.md` and this file (the
  `cs-template` block).
- csorchestrator (generated, never edited): `.github/workflows/csoptimization.yml` and
  `.github/workflows/csoptimization-retry.yml`.
- The project: everything else.
<!-- cs-template:end -->

## csoptimization

Non-linear optimisation libraries

- **The skill for the projects using the libraries**: [agent-plugin/skills/csoptimization-libs/SKILL.md](agent-plugin/skills/csoptimization-libs/SKILL.md),
  the Claude Code plugin `csoptimization` of the `cscosine` marketplace (`cscosine/.github`). A change of a library's
  public API, packages or components, or of the release, updates it in the same PR (or, for a change in a library
  repository, in the csoptimization PR that moves to it); its `version` in `agent-plugin/.claude-plugin/plugin.json`
  follows the csoptimization version. Test it with `claude --plugin-dir agent-plugin`.
- **Sanitize tests that crash at random here** (`SegFault` at the start, different tests each time, no sanitizer report):
  an old Clang on a recent kernel, not the code. Run them with `setarch -R ctest ...`, with a `ctest` that is not a snap's:
  [csCMake, Sanitize](https://github.com/cscosine/csCMake/blob/main/docs/user/quality.md#sanitize).
