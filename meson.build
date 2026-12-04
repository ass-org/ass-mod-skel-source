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

mod_inc = include_directories('meta', '../ass-sdk/include')

shared_library(
  'mod_skel_source',
  ['src/mod_main.c'],
  include_directories: mod_inc,
  install: true,
  install_dir: get_option('libdir') / 'ass' / 'mods',
)
