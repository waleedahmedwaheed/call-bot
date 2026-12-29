import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHROMEDRIVER_PATH = os.getenv(
    "CHROMEDRIVER_PATH",
    str(ROOT / "driver" / "chromedriver.exe"),
)

USERNAME = os.getenv("VICIDIAL_USERNAME", "")
PASSWORD = os.getenv("VICIDIAL_PASSWORD", "")

URL = os.getenv(
    "VICIDIAL_URL",
    "https://acesolutions2.avatarpro.co.uk/agc/vicidial.php",
)

CALLDEAD = os.getenv(
    "VICIDIAL_CALL_DEAD",
    "https://acesolutions2.avatarpro.co.uk/agc/images/agc_live_call_DEAD.gif",
)
CALLON = os.getenv(
    "VICIDIAL_CALL_ON",
    "https://acesolutions2.avatarpro.co.uk/agc/images/agc_live_call_ON.gif",
)
CALLOFF = os.getenv(
    "VICIDIAL_CALL_OFF",
    "https://acesolutions2.avatarpro.co.uk/agc/images/agc_live_call_OFF.gif",
)
