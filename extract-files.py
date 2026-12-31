#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from pathlib import Path

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/flame-miuicamera',
    'vendor/xiaomi/flame',
]


def lib_fixup_system_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'system' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    'vendor.xiaomi.hardware.campostproc@1.0': lib_fixup_system_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'system/lib64/libcamera_algoup_jni.xiaomi.so': blob_fixup()
        .add_needed('libgui_shim_miuicamera.so')
        .sig_replace('08 AD 40 F9', '08 A9 40 F9'),
    'system/lib64/libcamera_mianode_jni.xiaomi.so': blob_fixup()
        .add_needed('libgui_shim_miuicamera.so'),
    'system/lib64/libmicampostproc_client.so': blob_fixup()
        .remove_needed('libhidltransport.so'),
    'system/priv-app/MiuiCamera/MiuiCamera.apk': blob_fixup()
        .apktool_patch('patches'),
    'product/app/MiuiScanner/MiuiScanner.apk': blob_fixup()
        .apktool_patch('scanner-patches'),
}  # fmt: skip

module = ExtractUtilsModule(
    'flame-miuicamera',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)


def enable_miuicamera_dexpreopt():
    bp_path = Path(module.vendor_path) / 'Android.bp'
    old = bp_path.read_text()
    target = (
        '    name: "MiuiCamera",\n'
        '    owner: "xiaomi",\n'
        '    apk: "proprietary/system/priv-app/MiuiCamera/MiuiCamera.apk",\n'
        '    overrides: [\n'
        '        "Aperture",\n'
        '    ],\n'
        '    certificate: "platform",\n'
        '    dex_preopt: {\n'
        '        enabled: false,\n'
        '    },\n'
        '    privileged: true,'
    )
    repl = (
        target.replace('enabled: false,', 'enabled: true,')
        + '\n    enforce_uses_libs: false,'
        + '\n    optional_uses_libs: ['
        + '\n        "androidx.window.extensions",'
        + '\n        "androidx.window.sidecar",'
        + '\n    ],'
    )
    if target in old:
        bp_path.write_text(old.replace(target, repl, 1))


if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
    enable_miuicamera_dexpreopt()
