# ASS Mod Skeleton Source - manage.py per-project hooks
from pathlib import Path

from manage_lib.build_helpers import (
    configure_native_project,
    copy_file_to,
    doctor_native_project,
    find_built_artifact,
    get_project_install_dir,
    install_distro_project,
    make_native_project,
)

TARGETS = [
    {
        "name": "mod_skel_source",
        "kind": "shared_lib",
        "sources": ["src/mod_main.c"],
        "include_dirs": ["meta", "../ass-sdk/include"],
    }
]


def do_doctor(context, proj, proj_dir: Path) -> None:
    doctor_native_project(context, proj)


def do_configure(context, proj, proj_dir: Path) -> None:
    configure_native_project(context, proj, proj_dir, TARGETS)


def do_make(context, proj, proj_dir: Path) -> None:
    make_native_project(context, proj, proj_dir)


def do_install(context, proj, proj_dir: Path) -> None:
    if install_distro_project(context, proj, proj_dir):
        return
    inst_dir = get_project_install_dir(context, proj.name)
    mod_lib = find_built_artifact(context, proj_dir, "mod_skel_source", kind="shared_lib")
    copy_file_to(mod_lib, inst_dir)
