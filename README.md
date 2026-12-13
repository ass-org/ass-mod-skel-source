# ASS Skeleton Mod (`ass-mod-skel-source`)

Reference C11 template mod for **ASS (Advanced Streaming Software)**, implementing a custom source (`ASS_SOURCE_CUSTOM`).

> See the central **[ASS Modding Guide](../ass/docs/modding.md)** for full documentation on workspace layout, IDE integration, live dev hot-reload into `install/ass-desktop/data/mods/`, unit test auto-discovery, shaders, and bundling.

## Features
- Pure C11 + SDL3 + ASS SDK only (no `<stdio.h>`, `<stdlib.h>`, `<string.h>` in mod sources).
- Built-in unit test example in [tests/test_mod_skel_source.c](tests/test_mod_skel_source.c).
- Auto-compiled `.hlsl` shaders under `shaders/`.

## Quick Start

From the parent directory of ass, that should also containt a directory named ass-mod-skel-source:
```sh
# Windows
.\ass\shell.cmd
# or MacOS
./ass/shell.command
# or Linux
./ass/shell
```

You should have a bash shell with this prompt:
```
(ass-shell) user@machine:~/workspace-dir$ 
```

Then you can use auto-complete with `ass/maange.py <tab><tab>` and those examples:

```bash
ass/manage.py setup mod-skel-source
ass/manage.py build mod-skel-source
ass/manage.py test mod-skel-source
ass/manage.py install mod-skel-source
```
For release-with-debug-info builds, you can `export BUILD_TYPE=RelWithDebInfo` before running setup.

More documentation available in [../ass/docs/modding.md](../ass/docs/modding.md).
