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

# NOTE: Meson is used exclusively for Linux builds.
# Windows builds use MSBuild / Visual Studio (build-win/ass-mod-skel-source.sln).
# macOS builds use native Xcode project (build-mac/ass-mod-skel-source.xcodeproj).
project('ass-mod-skel-source', 'c',
  version : files('VERSION'),
  default_options : [
    'c_std=gnu11',
    'warning_level=2',
    'b_lundef=true',
  ]
)

if host_machine.system() != 'linux'
  error('Meson build is supported exclusively on Linux.')
endif

cc = meson.get_compiler('c')
fs = import('fs')

sdk_root = get_option('ass_sdk_path')
sdk_build_dir = get_option('ass_sdk_build_dir')
ass_build_dir = get_option('ass_build_dir')
if sdk_root == ''
  sdk_inc = include_directories('../ass-sdk/include/ass', '../ass-sdk/include/tx', '../ass-sdk/include/third_party')
  sdk_lib_dirs = [
    meson.current_source_dir() / '../ass-sdk' / sdk_build_dir,
    meson.current_source_dir() / '../ass-sdk/build-lin/Debug',
    meson.current_source_dir() / '../ass-sdk/build-lin/RelWithDebInfo',
    meson.current_source_dir() / '../install/ass-sdk/lib',
    meson.current_source_dir() / '../prebuilt/ass-sdk/lib',
  ]
else
  sdk_inc = include_directories(sdk_root / 'include')
  sdk_lib_dirs = [sdk_root / sdk_build_dir, sdk_root / 'lib']
endif

sdl3_dir = meson.current_source_dir() / '../ass-desktop/external/linux64/SDL3'
if not get_option('use_system_sdl3') and fs.is_dir(sdl3_dir)
  sdl3_dep = declare_dependency(
    include_directories : include_directories('../ass-desktop/external/linux64/SDL3/include'),
    dependencies : [cc.find_library('SDL3', dirs : [sdl3_dir / 'lib'], required : true)]
  )
else
  sdl3_dep = dependency('sdl3', required : true)
endif

ass_sdk_dep = dependency('ass-sdk', required : false)
if ass_sdk_dep.found()
  sdk_deps = [ass_sdk_dep]
else
  ass_engine_stub = cc.find_library('ass-engine', dirs : sdk_lib_dirs, required : true)
  ass_ui_stub = cc.find_library('ass-ui', dirs : sdk_lib_dirs, required : true)
  sdk_deps = [ass_engine_stub, ass_ui_stub]
endif

# Optional bundled library template (built by manage.py setup mod-skel-source (scripts/manage_hooks.py)):
# xyz_local_dir = meson.current_source_dir() / 'external/linux64/XYZ'
# if not fs.is_file(xyz_local_dir / 'include/xyz.h')
#   error('Missing bundled libXYZ in external/linux64/XYZ. Run: ../ass/manage.py setup mod-skel-source')
# endif
# xyz_lib = cc.find_library('XYZ', dirs : [xyz_local_dir / 'lib'], required : true)
# xyz_dep = declare_dependency(
#   include_directories : include_directories('external/linux64/XYZ/include'),
#   dependencies : [xyz_lib],
# )

deps = sdk_deps + [sdl3_dep]
c_args = []
sources = files('src/mod_skel_source.c')

mod_inc_dirs = [sdk_inc, include_directories('meta')]
if fs.is_dir('include')
  mod_inc_dirs += [include_directories('include')]
endif

mod_skel_source_lib = shared_library('mod_skel_source',
  sources,
  include_directories : mod_inc_dirs,
  dependencies : deps,
  c_args : c_args,
  build_rpath : '$ORIGIN',
  install_rpath : '$ORIGIN',
  install : true,
)

test_mod_skel_source = executable('test_mod_skel_source',
  'tests/test_mod_skel_source.c',
  include_directories : mod_inc_dirs,
  dependencies : [sdl3_dep],
  c_args : c_args,
)
test('unit',
  test_mod_skel_source,
  args : [mod_skel_source_lib.full_path()],
  env : {'LD_LIBRARY_PATH': ':'.join(sdk_lib_dirs + [sdl3_dir / 'lib'])},
  depends : [mod_skel_source_lib],
)
