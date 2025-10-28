from typing import List, Dict, Any
from .models import IngestInput
from .utils import now_utc

class GlobalState:
    def __init__(self):
        self.entries: List[Dict[str, Any]] = []
        # simple calibration memory
        self.calibration = {"attractor_shift": {"success": 0, "total": 0},
                            "meaning_migration": {"success": 0, "total": 0}}

    def add_entry(self, payload: IngestInput) -> int:
        item = payload.dict()
        item["_time"] = now_utc()
        self.entries.append(item)
        return len(self.entries) - 1

    def last_entries(self, k: int = 6) -> List[Dict[str, Any]]:
        return self.entries[-k:]
