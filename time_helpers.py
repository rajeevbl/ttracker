import datetime
from zoneinfo import ZoneInfo

USWEST_TZ = ZoneInfo('America/Los_Angeles')

def time_now(tz: ZoneInfo = USWEST_TZ) -> str:
    return datetime.datetime.now(tz).isoformat()