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

#include "ass_sdk.h"
#include "version.h"

#ifdef _WIN32
#define ASS_MOD_EXPORT __declspec(dllexport)
#else
#define ASS_MOD_EXPORT __attribute__((visibility("default")))
#endif

ASS_MOD_EXPORT int ass_mod_api_version(void)
{
    return ASS_SDK_API_VERSION;
}

ASS_MOD_EXPORT const char* ass_mod_version(void)
{
    return ASS_VERSION_STRING;
}
