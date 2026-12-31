#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from the proprietary version
include vendor/xiaomi/flame-miuicamera/BoardConfigVendor.mk

MIUICAMERA_PATH := device/xiaomi/flame-miuicamera

# Properties
TARGET_SYSTEM_PROP += $(MIUICAMERA_PATH)/props/system.prop
TARGET_VENDOR_PROP += $(MIUICAMERA_PATH)/props/vendor.prop

# Sepolicy
BOARD_VENDOR_SEPOLICY_DIRS += $(MIUICAMERA_PATH)/sepolicy/vendor
SYSTEM_EXT_PUBLIC_SEPOLICY_DIRS += $(MIUICAMERA_PATH)/sepolicy/public
SYSTEM_EXT_PRIVATE_SEPOLICY_DIRS += $(MIUICAMERA_PATH)/sepolicy/private
