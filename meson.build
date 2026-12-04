# ASS Mod Skeleton Source - Meson Linux build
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
if fs.is_dir('../ass-sdk/include')
  sdk_inc_path = '../ass-sdk/include'
elif fs.is_dir('../installs/ass-sdk/include')
  sdk_inc_path = '../installs/ass-sdk/include'
else
  sdk_inc_path = '../prebuilts/ass-sdk/include'
endif
mod_inc = include_directories('meta', sdk_inc_path)

shared_library(
  'mod_skel_source',
  ['src/mod_main.c'],
  include_directories: mod_inc,
  install: true,
  install_dir: get_option('libdir') / 'ass' / 'mods',
)
