import datetime, json
from typing import Any

def now_utc() -> str:
    return datetime.datetime.utcnow().isoformat() + "Z"

def jsonable(obj: Any):
    def default(o):
        try:
            return o.__dict__
        except Exception:
            return str(o)
    return json.loads(json.dumps(obj, default=default))
