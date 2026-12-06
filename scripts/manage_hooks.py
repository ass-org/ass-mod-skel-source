# ASS Mod Skeleton Source - manage.py per-project hooks
# This file is part of ASS.
#
# ASS is free software: you can redistribute it and/or modify it under the terms of the Affero GNU
# General Public License as published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# ASS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even
# the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Affero GNU
# General Public License for more details.
#
# You should have received a copy of the Affero GNU General Public License along with ASS.
# If not, see <https://www.gnu.org/licenses/>
#
# Copyright 2026 ludolpif <ludolpif@ass-project.org> and ASS contributors.

import logging
from pathlib import Path

from manage_lib.ass_runtime import prepare_ass_targets
from manage_lib.build_helpers import (
    build_output_dir,
    configure_native_project,
    copy_file_to,
    doctor_native_project,
    find_built_artifact,
    get_project_install_dir,
    host_arch_subdir,
    install_distro_project,
    make_native_project,
    resolve_dep_dir,
)
from manage_lib.utils import run_cmd

logger = logging.getLogger(__name__)

TARGETS = [
    {
        "name": "mod_skel_source",
        "kind": "shared_lib",
        "sources": ["src/mod_main.c"],
        "include_dirs": ["meta", "../ass-sdk/include"],
        "frameworks": ["SDL3"],
        "link_sdk": True,
        "link_sdk_stubs": ["ass-engine", "ass-ui"],
        "visibility_hidden": True,
    }
]


def do_doctor(context, proj, proj_dir: Path) -> None:
    doctor_native_project(context, proj)


def do_configure(context, proj, proj_dir: Path) -> None:
    configure_native_project(context, proj, proj_dir, TARGETS, target_enricher=prepare_ass_targets)


def do_make(context, proj, proj_dir: Path) -> None:
    make_native_project(context, proj, proj_dir)
    # Stage into local ass-desktop build output if present so edit-run cycles pick up the mod immediately
    desktop_ws = context.paths.workspace_dir / "ass-desktop"
    if desktop_ws.is_dir():
        desktop_out = build_output_dir(context, desktop_ws)
        if desktop_out.is_dir():
            mod_lib = find_built_artifact(context, proj_dir, "mod_skel_source", kind="shared_lib")
            if mod_lib.is_file():
                copy_file_to(mod_lib, desktop_out / "data" / "mods" / "ass-mod-skel-source" / host_arch_subdir(context))


def do_test(context, proj, proj_dir: Path) -> None:
    mod_lib = find_built_artifact(context, proj_dir, "mod_skel_source", kind="shared_lib")
    ext = ".exe" if context.host.sys_platform == "win32" else ""
    candidates: list[Path] = []
    desktop_ws = context.paths.workspace_dir / "ass-desktop"
    if desktop_ws.is_dir():
        candidates.append(build_output_dir(context, desktop_ws) / f"ass{ext}")
    desktop_dep = resolve_dep_dir(context, "desktop")
    if desktop_dep:
        candidates.append(desktop_dep / f"ass{ext}")

    ass_bin = next((c for c in candidates if c.is_file()), None)
    if not ass_bin:
        logger.info("[mod-skel-source] Host 'ass' binary not found; skipping mod load test.")
        return

    flags = ["--self-test", "--require-mod", "--test-mod", str(mod_lib)]
    if getattr(context.options, "without_gpu", False):
        flags.append("--without-gpu")
    run_cmd(proj_dir, [ass_bin, *flags])


def do_install(context, proj, proj_dir: Path) -> None:
    if install_distro_project(context, proj, proj_dir):
        return
    inst_dir = get_project_install_dir(context, proj.name)
    arch_dir = inst_dir / host_arch_subdir(context)
    mod_lib = find_built_artifact(context, proj_dir, "mod_skel_source", kind="shared_lib")
    copy_file_to(mod_lib, arch_dir)
