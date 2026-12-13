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

from pathlib import Path

from manage_lib.ass.mods import stage_mod_package
from manage_lib.ass.shaders import ensure_build_shader_compiler, stage_mod_shaders
from manage_lib.builders.build_helpers import (
    build_output_dir,
    configure_native_project,
    doctor_native_project,
    find_built_artifact,
    get_project_install_dir,
    install_distro_project,
    make_native_project,
)


def do_doctor(context, proj, proj_dir: Path) -> None:
    doctor_native_project(context, proj)


def do_setup(context, proj, proj_dir: Path) -> None:
    if (proj_dir / "shaders").is_dir():
        ensure_build_shader_compiler(context)


def do_configure(context, proj, proj_dir: Path) -> None:
    # Linux uses Meson; Windows (.sln/.vcxproj) and macOS (.xcodeproj) are committed native projects.
    if context.host.sys_platform in ("linux", "steamrt"):
        configure_native_project(context, proj, proj_dir, [])


def do_make(context, proj, proj_dir: Path) -> None:
    make_native_project(context, proj, proj_dir)
    # Automatically compiles any .hlsl files placed in shaders/
    stage_mod_shaders(context, proj_dir, build_output_dir(context, proj_dir), compile_now=True)


def do_install(context, proj, proj_dir: Path) -> None:
    if install_distro_project(context, proj, proj_dir):
        return
    inst_dir = get_project_install_dir(context, proj.name)
    mod_lib = find_built_artifact(context, proj_dir, "mod_skel_source", kind="shared_lib")
    stage_mod_package(
        context,
        proj_dir,
        inst_dir,
        "mod_skel_source",
        built_lib=mod_lib,
        compile_shaders=True,
        built_shaders_dir=build_output_dir(context, proj_dir) / "shaders",
    )
