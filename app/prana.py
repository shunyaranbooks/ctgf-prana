from .state import GlobalState
from .models import UpdateInput

class PRANA:
    """
    Calibration loop: log early-signal outcomes to adjust trust/weights (simplified).
    """
    def __init__(self, state: GlobalState):
        self.state = state

    def update(self, payload: UpdateInput):
        key = payload.early_signal
        if key not in self.state.calibration:
            self.state.calibration[key] = {"success": 0, "total": 0}
        self.state.calibration[key]["total"] += 1
        if payload.observed:
            self.state.calibration[key]["success"] += 1
