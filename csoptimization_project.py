#!/usr/bin/env python3
"""The recipe of csoptimization: the optimisation libraries built for
every platform against the releases of csfoundation and third_party_base_libs.

    csorchestrator describe
    csorchestrator run
    csorchestrator generate github
"""

import tomllib
from pathlib import Path

from csorchestrator.api import (
    DEBUG,
    PARANOID,
    REL_WITH_DEB_INFO,
    RELEASE,
    Check,
    CsCMake,
    Project,
    Recipe,
    Triggers,
    Use,
    cscmake,
    smoke,
)

GIT = "https://github.com/cscosine"
VERSION = tomllib.loads((Path(__file__).parent / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
"""The version of the release, the final one: the project's (``pyproject.toml``)."""
CSCMAKE_REF = "v1.0.0"
BRANCH = "main"
"""Of every library: a release's manifest has the commits it was built from."""
CONFIGURATIONS = (DEBUG, RELEASE, REL_WITH_DEB_INFO, PARANOID)
CHECKS = (Check.TIDY, Check.COVERAGE, Check.SANITIZE)
"""On GitHub in one job, Ubuntu 24.04 x64 Clang; here with ``run -p quality``, of what is built."""


def create_recipe() -> Recipe:
    p = Project("csoptimization", variants=cscmake.default_variants(), git=GIT, depth=1, version=VERSION)
    cs_cmake = p.repo("csCMake", ref=CSCMAKE_REF)
    tpl = p.provider("third_party_base_libs", version="0.1.0")
    foundation = p.provider("csfoundation", version="0.1.0")

    block_matrix = p.repo("csBlockMatrix", ref=BRANCH).build(CsCMake(*CONFIGURATIONS, checks=CHECKS))
    block_matrix.depends_on(foundation["csCore"], tpl["eigen3"]).depends_on(tpl["Catch2"], use=Use.TEST).publish()

    nelson = p.repo("csNelson", ref=BRANCH).build(CsCMake(*CONFIGURATIONS, checks=CHECKS))
    nelson.depends_on(block_matrix, foundation["csCore"], tpl["eigen3"]).depends_on(tpl["Catch2"], use=Use.TEST)
    nelson.depends_on(foundation["csLie", "csCamera"], use=Use.BUILD_ONLY)  # its samples: a bundle adjustment
    nelson.publish()

    # the sample of each library, sample/ in its repository: built alone on a clean machine against the packages just
    # made, and started on another one
    for library in (block_matrix, nelson):
        sample = p.consumer(f"{library.name}Example", folder=library.folder("sample"), checkouts=[cs_cmake])
        sample.build(CsCMake(RELEASE)).depends_on(library)
        passed = smoke.output_has(f"{library.name}: passed")
        sample.deployment("sample").smoke(f"bin/{library.name}Example", assessor=passed)

    # Monday 05:10 CET: after csfoundation, before csImgTracker
    return p.recipe(triggers=Triggers(branches=("main",), schedule="10 4 * * 1"))
