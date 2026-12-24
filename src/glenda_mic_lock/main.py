import time
import comtypes
from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import EDataFlow, ERole, IAudioEndpointVolume, IMMDeviceEnumerator
from glenda_mic_lock.lib_mic import get_interval_check_mic, get_volume_config, set_mic_volume_percent,get_mic_volume_percent

def get_mic_volume_endpoint(role=ERole.eConsole):
    enumerator = comtypes.CoCreateInstance(
        comtypes.GUID("{BCDE0395-E52F-467C-8E3D-C4579291692E}"),
        IMMDeviceEnumerator,
        CLSCTX_ALL,
    )
    device = enumerator.GetDefaultAudioEndpoint(EDataFlow.eCapture.value, role.value)
    interface = device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    return cast(interface, POINTER(IAudioEndpointVolume))


def watch_mic_volume(interval: float = 0.25, threshold_pct: float = 0.5):
    comtypes.CoInitialize()
    try:
        vol = get_mic_volume_endpoint()
        last_level = vol.GetMasterVolumeLevelScalar() * 100.0
        last_mute = bool(vol.GetMute())
        print(f"Start wtach: {last_level:.1f}% | Mute: {last_mute}")

        while True:
            # print(f"Interval : {interval}")
            interval = get_interval_check_mic()
            # print(f"Intervel loop set : {interval}")
            time.sleep(interval)
            cur_level = vol.GetMasterVolumeLevelScalar() * 100.0
            cur_mute = bool(vol.GetMute())

            if abs(cur_level - last_level) >= threshold_pct or cur_mute != last_mute:
                print(f"Change detect -> Volume: {cur_level:.1f}% | Mute: {cur_mute}")
                last_level = cur_level
                last_mute = cur_mute
                # ปรับ set_mic_volume_percent(100) เป็น set_mic_volume_percent(get_volume_config())
                # ก่อนปรับแก้ ของเดิมปรับที่ 100 ตลอดไม่ได้อ่านจาก config
                set_mic_volume_percent(get_volume_config())

                
    except KeyboardInterrupt:
        print("\nStop watching")
    finally:
        comtypes.CoUninitialize()

def start_step():
    print(f"Volume config : {get_volume_config():.2f}")
    print(f"Interval check : {get_interval_check_mic():.2f}")

if __name__ == "__main__":
    # print(get_mic_volume_percent())
    start_step()
    try : 
        if get_mic_volume_percent() < get_volume_config() or get_mic_volume_percent() > get_volume_config():
            print(get_volume_config())
            set_mic_volume_percent(get_volume_config())
    except Exception as e :
        print("Can't check volume : ",e)

    watch_mic_volume(interval=get_interval_check_mic(), threshold_pct=0.5)
