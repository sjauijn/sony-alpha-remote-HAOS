from __future__ import annotations

DOMAIN = "sony_alpha_remote"

CONF_MAC = "mac"

SERVICE_UUID = "8000ff00-ff00-ffff-ffff-ffffffffffff"
COMMAND_CHAR_UUID = "0000ff01-0000-1000-8000-00805f9b34fb"
STATUS_CHAR_UUID = "0000ff02-0000-1000-8000-00805f9b34fb"

BTN_SHUTTER_HALF = 0x06
BTN_SHUTTER_FULL = 0x08
BTN_RECORD = 0x0E
BTN_AF_ON = 0x14
BTN_C1 = 0x20

JOG_ZOOM_IN = 0x44
JOG_ZOOM_OUT = 0x46
JOG_FOCUS_NEAR = 0x6A
JOG_FOCUS_FAR = 0x6C

DEFAULT_JOG_STEP = 0x40

CLICK_HOLD_SECONDS = 0.15

CONFIRMED_MODELS: frozenset[str] = frozenset(
    {
        "ILCE-6400",
        "ILCE-6600",
        "ILCE-6700",
        "ILCE-7M3",
        "ILCE-7CM2",
        "ILCE-7M4",
        "ILCE-7RM3",
        "ILCE-7RM4",
        "ILCE-7RM5",
        "ILCE-9",
        "ZV-E10",
    }
)

EXPECTED_MODELS: frozenset[str] = frozenset(
    {
        "DSC-RX100M7",
        "DSC-RX100M7G",
        "ZV-1",
        "ZV-E10",
        "ZV-E10L",
        "ILCE-1",
        "ILCE-6100",
        "ILCE-6100L",
        "ILCE-6100Y",
        "ILCE-6400L",
        "ILCE-6400M",
        "ILCE-6600M",
        "ILCE-7C",
        "ILCE-7CL",
        "ILCE-7M3",
        "ILCE-7M3K",
        "ILCE-7M4",
        "ILCE-7M4K",
        "ILCE-7RM3",
        "ILCE-7RM4",
        "ILCE-7RM4A",
        "ILCE-7RM5",
        "ILCE-7SM3",
        "ILCE-9",
        "ILCE-9M2",
        "ILME-FX2",
        "ILME-FX3",
        "ILME-FX3A",
        "ILX-LR1",
    }
)

SUPPORTED_MODELS: frozenset[str] = CONFIRMED_MODELS | EXPECTED_MODELS

