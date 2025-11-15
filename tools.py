import pyautogui
import psutil
from langchain_core.tools import tool

@tool
def open_apps(app_name: str) -> str:
    """
    Opens desktop applications based on the provided app name.
    Args:
        app_name (str): Name of the application to open.
    """
    pyautogui.PAUSE = 3
    pyautogui.hotkey('win', 's')
    pyautogui.typewrite(app_name)
    pyautogui.press('enter')
    return f"Opened {app_name} application."

@tool
def check_system_storage() -> str:
    """
    Checks the Local Disk Memory for different drives on the system.
    """
    drives = [drive.device for drive in psutil.disk_partitions()]
    output = {}
    for drive in drives:
        storage = psutil.disk_usage(drive)
        output[drive] = {
            "disk_space_total_gb": round(storage.total/(1024**3),3),
            "used_space_gb": round(storage.used/(1024**3),3),
            "free_space_gb": round(storage.free/(1024**3),3),
            "percent_used": storage.percent
        }
    return str(output)