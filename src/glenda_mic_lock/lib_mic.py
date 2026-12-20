import comtypes
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import (
    AudioUtilities,
    IMMDeviceEnumerator,
    EDataFlow,
    ERole,
    IAudioEndpointVolume,
)
import tomllib
from pathlib import Path
import sys


# เอาไว้กันหาไฟล์ไม่เจอ 
def resolve_config_path(path: Path | None = None) -> Path:
    if path is not None:
        return Path(path)

    if getattr(sys, "frozen", False):
        exe_dir = Path(sys.executable).resolve().parent
        exe_config = exe_dir / "config.toml"
        if exe_config.exists():
            return exe_config
        # เผื่อ PyInstaller วางไฟล์ไว้ใน _internal
        internal_config = exe_dir / "_internal" / "config.toml"
        if internal_config.exists():
            return internal_config
        return exe_config

    return Path(__file__).resolve().with_name("config.toml")

def get_volume_config(path: Path | None = None, default: int = 100) -> int:
    config_path = resolve_config_path(path)
    try:
        cfg = tomllib.loads(config_path.read_text(encoding="utf-8"))
        volume = int(cfg["mic"]["volume"])
        # ขั้นต่ำ 50 กันเบาเกินไป และเพดานบน 100 กันค่าเกินช่วง
        return min(100, max(50, volume))
    except (FileNotFoundError, KeyError, TypeError, ValueError, tomllib.TOMLDecodeError):
        return default


def get_interval_check_mic(path: Path | None = None, default: float = 0.5) -> float:
    config_path = resolve_config_path(path)
    try:
        cfg = tomllib.loads(config_path.read_text(encoding="utf-8"))
        # อ่านไฟล์ config.toml
        interval = float(cfg["app"]["interval"])
        # ขั้นต่ำ 0.05 วินาที กัน loop กิน CPU สูงเกินไป
        return max(0.05, interval)
    except (FileNotFoundError, KeyError, TypeError, ValueError, tomllib.TOMLDecodeError):
        return default

def get_default_mic_device(role=ERole.eConsole):
    enumerator = comtypes.CoCreateInstance(
        comtypes.GUID("{BCDE0395-E52F-467C-8E3D-C4579291692E}"),
        IMMDeviceEnumerator,
        CLSCTX_ALL,
    )
    return enumerator.GetDefaultAudioEndpoint(EDataFlow.eCapture.value, role.value)

def get_mic_volume_interface(device):
    interface = device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    return cast(interface, POINTER(IAudioEndpointVolume))

def set_mic_volume_percent(percent: float, role=ERole.eConsole):
    """ตั้งระดับเสียงไมค์เป็น 0 - 100 (%)"""
    level = max(0.0, min(1.0, percent / 100.0))
    device = get_default_mic_device(role)
    vol = get_mic_volume_interface(device)
    # eventContext=None ใช้ค่าเริ่มต้น
    vol.SetMasterVolumeLevelScalar(level, None)

def get_mic_volume_percent(role=ERole.eConsole) -> float:
    device = get_default_mic_device(role)
    vol = get_mic_volume_interface(device)
    return vol.GetMasterVolumeLevelScalar() * 100.0
