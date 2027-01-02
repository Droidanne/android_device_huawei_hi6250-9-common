#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-License-Identifier: Apache-2.0
#
# Hi6250 EMUI 9.1 common blob extraction for LineageOS 23.2.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'extract-utils'))

from extract_utils.fixups_blob import blob_fixup, blob_fixups_user_type
from extract_utils.fixups_lib import lib_fixups
from extract_utils.main import ExtractUtils, ExtractUtilsModule

blob_fixups: blob_fixups_user_type = {
    (
        "vendor/lib64/hw/audio.primary.hi6250.so",
        "vendor/lib/libhivwservice.so",
        "vendor/lib64/libhivwservice.so",
    ): blob_fixup().add_needed('libprocessgroup.so'),
    (
        "vendor/lib/hw/gralloc.hi6250.so",
        "vendor/lib64/hw/gralloc.hi6250.so",
    ): blob_fixup().add_needed('libhidlbase.so'),
    (
        "vendor/lib64/libcamera_algo.so",
    ): blob_fixup().add_needed('libshim_ui.so'),
    (
        "vendor/lib/hw/hwcomposer.hi6250.so",
        "vendor/lib64/hw/hwcomposer.hi6250.so",
    ): blob_fixup().replace_needed('libui.so', 'libui-v28.so'),
    (
        "vendor/lib64/libbt-vendor-bcm.so",
    ): blob_fixup().fix_soname(),
    (
        "vendor/lib/libwvhidl.so",
    ): blob_fixup().replace_needed('libprotobuf-cpp-lite.so', 'libprotobuf-cpp-lite-v29.so'),
    (
        "vendor/etc/init/android.hardware.secure_element@1.0-service.rc",
    ): blob_fixup().regex_replace(r'android.hardware.secure_element@1.0-service', r'android.hardware.secure_element@1.0-service.hisi'),
    (
        "vendor/etc/init/android.hardware.drm@1.1-service.widevine.rc",
    ): blob_fixup().regex_replace(r'( +interface android\.hardware\.drm@1\.)1(::I(?:Crypto|Drm)Factory widevine\n)', r'\g<1>0\g<2>\g<1>1\g<2>'),
    (
        "vendor/etc/init/vendor.huawei.hardware.fm@1.0-service.rc",
    ): blob_fixup().regex_replace(r' +interface vendor\.huawei\.hardware\.fm@1\.0::IFmControl default\n', ''),
    (
        "vendor/bin/hostapd_hisi",
    ): blob_fixup().add_needed('libshim_binder.so'),
    (
        "vendor/etc/camera/bshutter/default/algo.xml",
        "vendor/etc/camera/bshutter/default/info.xml",
        "vendor/etc/camera/configeffect/default/gcd.xml",
        "vendor/etc/camera/configeffect/default/rawnf.xml",
        "vendor/etc/camera/configeffect/default/sharpen.xml",
        "vendor/etc/camera/configeffect/default/yuvnf.xml",
        "vendor/etc/camera/configeffect/digitalzoom/default/gcd.xml",
        "vendor/etc/camera/configeffect/digitalzoom/default/rawnf.xml",
        "vendor/etc/camera/configeffect/digitalzoom/default/sharpen.xml",
        "vendor/etc/camera/configeffect/digitalzoom/default/yuvnf.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/rawnf.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/rawnf_aux.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/sharpen.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/sharpen_aux.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/yuvnf.xml",
        "vendor/etc/camera/configeffect/multidenoise/default/yuvnf_aux.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/gcd.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/gcd_aux.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/rawnf.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/rawnf_aux.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/sharpen.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/sharpen_aux.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/yuvnf.xml",
        "vendor/etc/camera/configeffect/opticalzoom/default/yuvnf_aux.xml",
        "vendor/etc/camera/davinci/default/hdr.xml",
        "vendor/etc/camera/davinci/default/imgproc.xml",
        "vendor/etc/camera/davinci/default/multiframe.xml",
        "vendor/etc/camera/davinci/default/nicefood/imgproc.xml",
        "vendor/etc/camera/dcsr/dcsr.xml",
        "vendor/etc/camera/filter/filter.xml",
        "vendor/etc/camera/hwbeauty/default/hwbeauty_params.xml",
        "vendor/etc/camera/hwscope/default/hwsz.xml",
        "vendor/etc/camera/mmi7cm/default/mmi7cmConfig.xml",
        "vendor/etc/camera/multidenoise/default/multiframe.xml",
        "vendor/etc/camera/multidenoise/multidenoise.xml",
        "vendor/etc/camera/opticalzoom/default/hwnie.xml",
        "vendor/etc/camera/opticalzoom/default/hwnie_co.xml",
        "vendor/etc/camera/opticalzoom/default/hwnie_star.xml",
        "vendor/etc/camera/opticalzoom/default/hwoz.xml",
        "vendor/etc/camera/opticalzoom/default/multiframe.xml",
        "vendor/etc/camera/smartae/default/SmartAE.xml",
        "vendor/etc/camera/tracking/targettracking.xml",
        "vendor/etc/camera/watermark/param.xml",
    ): blob_fixup().regex_replace('gb2312', 'iso-8859-1').regex_replace('GB2312', 'iso-8859-1').regex_replace('xmlversion', 'xml version'),
    (
        "lib/libfm_jni.so",
        "lib64/libfm_jni.so",
    ): blob_fixup().binary_regex_replace(b'com/huawei/android/hardware/fmradio/FmReceiverJNI', b'hisi/fmradio/FmReceiverJNI\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'),
}  # fmt: skip

module = ExtractUtilsModule(
    'hi6250-9-common',
    'huawei',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
)

if __name__ == '__main__':
    ExtractUtils.device(module).run()
