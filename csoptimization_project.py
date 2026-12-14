#!/usr/bin/env python3
"""csoptimization on csorchestrator 1.0 (branch ``feature/csorchestrator-1.0``): the optimisation libraries built for
every platform against the releases of csfoundation and third_party_base_libs.

    csorchestrator --recipe csoptimization_project.py describe
    csorchestrator --recipe csoptimization_project.py run
    csorchestrator --recipe csoptimization_project.py generate github
"""

import tomllib
from pathlib import Path

from csorchestrator.api.project import Project, standard_profiles
from csorchestrator.api.recipe import Recipe
from csorchestrator.backends.github_workflow import FromGit
from csorchestrator.domain.package import Use
from csorchestrator.domain.quality import Check
from csorchestrator.toolbox import cscmake
from csorchestrator.toolbox.cscmake import DEBUG, PARANOID, REL_WITH_DEB_INFO, RELEASE, CsCMake

GIT = "https://github.com/cscosine"
VERSION = tomllib.loads((Path(__file__).parent / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
"""The version of the release, the final one: the project's (``pyproject.toml``)."""
CSCMAKE_REF = "v1.4.0-rc3"
"""The first csCMake with csCMake in ``<workspace>/src/csCMake`` (its ``src`` layouts)."""
BRANCH = "feature/csorchestrator-1.0"
"""The libraries on csCMake's ``src`` layouts: a branch of each until the move to 1.0 is merged."""
CONFIGURATIONS = (DEBUG, RELEASE, REL_WITH_DEB_INFO, PARANOID)
CHECKS = (Check.TIDY, Check.COVERAGE, Check.SANITIZE)
"""On GitHub in one job, Ubuntu 24.04 x64 Clang; here with ``run -p quality``, of what is built."""


def create_recipe() -> Recipe:
    p = Project("csoptimization", variants=cscmake.default_variants(), git=GIT, depth=1, version=VERSION)
    p.repo("csCMake", ref=CSCMAKE_REF)
    tpl = p.provider("third_party_base_libs", version="0.2.0-rc1")
    foundation = p.provider("csfoundation", version="0.5.0-rc1")

    block_matrix = p.repo("csBlockMatrix", ref=BRANCH).build(CsCMake(*CONFIGURATIONS, checks=CHECKS))
    block_matrix.depends_on(foundation["csCore"], tpl["eigen3"]).depends_on(tpl["Catch2"], use=Use.TEST).publish()

    nelson = p.repo("csNelson", ref=BRANCH).build(CsCMake(*CONFIGURATIONS, checks=CHECKS))
    nelson.depends_on(block_matrix, foundation["csCore"], tpl["eigen3"]).depends_on(tpl["Catch2"], use=Use.TEST)
    nelson.depends_on(foundation["csLie", "csCamera"], use=Use.BUILD_ONLY)  # its samples: a bundle adjustment
    nelson.publish()
    return p.recipe(profiles=standard_profiles(), csorchestrator=FromGit("next"))
