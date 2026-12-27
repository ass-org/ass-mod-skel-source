/*
 * ASS (Advanced Streaming Software) - Mod Skeleton Source (fork to create new mods)
 * This file is part of ASS.
 *
 * ASS is free software: you can redistribute it and/or modify it under the terms of the Affero GNU
 * General Public License as published by the Free Software Foundation, either version 3 of the
 * License, or (at your option) any later version.
 *
 * ASS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even
 * the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Affero GNU
 * General Public License for more details.
 *
 * You should have received a copy of the Affero GNU General Public License along with ASS.
 * If not, see <https://www.gnu.org/licenses/>
 *
 * Copyright 2026 ludolpif <ludolpif@ass-project.org> and ASS contributors.
 * Copyright 2026 PUT HERE A NAME AND EMAIL
 */

#include "ass/ass_sdk.h"
#include "mod_version.h"

ASS_MOD_API uint32_t ass_mod_get_version(void)
{
    return ASS_VERSION_NUM(ASS_MOD_VERSION_MAJOR, ASS_MOD_VERSION_MINOR, ASS_MOD_VERSION_PATCH);
}

ASS_MOD_API uint32_t ass_mod_get_abi_version(void)
{
    return ASS_SDK_ABI_VERSION;
}

ASS_MOD_API uint32_t ass_mod_init(ecs_world_t* world, ecs_entity_t mod_entity, const char* mod_dir)
{
    (void)world;
    (void)mod_entity;
    app_warn(
        "[mod_skel_source] %s (ver=%s, dir=%s)",
        _("Skeleton source mod initialized"),
        ASS_MOD_VERSION_STRING,
        (mod_dir && mod_dir[0]) ? mod_dir : "(none)"
    );
    return ASS_MOD_SUCCESS;
}

ASS_MOD_API void ass_mod_shutdown(ecs_world_t* world)
{
    (void)world;
    app_info("[mod_skel_source] %s", _("Skeleton source mod shut down"));
}
