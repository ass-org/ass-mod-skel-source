# ASS Mod Skeleton Source - Meson Linux build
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

project(
  'ass-mod-skel-source',
  ['c'],
  version: files('VERSION'),
  default_options: ['c_std=gnu11', 'warning_level=2'],
)

if host_machine.system() != 'linux'
  error('Meson build is supported exclusively on Linux.')
endif

fs = import('fs')
cc = meson.get_compiler('c')
sdl3_dep = dependency('sdl3', required: true)

if fs.is_dir('../ass-sdk/include')
  sdk_inc_path = '../ass-sdk/include'
elif fs.is_dir('../installs/ass-sdk/include')
  sdk_inc_path = '../installs/ass-sdk/include'
else
  sdk_inc_path = '../prebuilts/ass-sdk/include'
endif

sdk_lib_dirs = []
foreach cand : [
  meson.current_source_dir() / '..' / 'installs' / 'ass-sdk' / 'lib',
  meson.current_source_dir() / '..' / 'prebuilts' / 'ass-sdk' / 'lib',
  meson.current_source_dir() / '..' / 'ass-sdk' / 'build-lin' / 'Debug',
  meson.current_source_dir() / '..' / 'ass-sdk' / 'build-lin' / 'RelWithDebInfo',
  get_option('prefix') / get_option('libdir') / 'ass' / 'sdk',
]
  if fs.is_dir(cand)
    sdk_lib_dirs += [cand]
  endif
endforeach

ass_sdk_lib = cc.find_library('ass-sdk', dirs: sdk_lib_dirs, required: true)
ass_engine_stub = cc.find_library('ass-engine', dirs: sdk_lib_dirs, required: true)
ass_ui_stub = cc.find_library('ass-ui', dirs: sdk_lib_dirs, required: true)

mod_inc = include_directories('meta', sdk_inc_path)

host_arch_dir = 'x64'
if host_machine.cpu_family() == 'aarch64'
  host_arch_dir = 'arm64'
elif host_machine.cpu_family() == 'arm'
  host_arch_dir = 'arm'
elif host_machine.cpu_family() == 'x86'
  host_arch_dir = 'x86'
endif

shared_library(
  'mod_skel_source',
  ['src/mod_main.c'],
  include_directories: mod_inc,
  dependencies: [sdl3_dep, ass_sdk_lib, ass_engine_stub, ass_ui_stub],
  gnu_symbol_visibility: 'hidden',
  install: true,
  install_dir: get_option('libdir') / 'ass' / 'mods' / 'ass-mod-skel-source' / host_arch_dir,
)
