import numpy as np
from .state import GlobalState
from .encoder import SimpleEncoder
from .surfaces import Surfaces
from .filtering import SimpleFilter
from .models import ForecastCard, PredictOutput, PredictExplanation

class CTGFEngine:
    def __init__(self, state: GlobalState, dim=4, K=8):
        self.state = state
        self.encoder = SimpleEncoder(dim=dim)
        self.surfaces = Surfaces(dim=dim, K=K)
        n = 4*K
        self.kf = SimpleFilter(n=n)
        self._pack_weights_into_filter()

    def _pack_weights_into_filter(self):
        w = np.concatenate([self.surfaces.w_A, self.surfaces.w_M,
                            self.surfaces.w_E, self.surfaces.w_R])
        self.kf.x = w.copy()

    def _unpack_filter_into_weights(self):
        K = self.surfaces.K
        w = self.kf.x
        self.surfaces.w_A = w[0:K]
        self.surfaces.w_M = w[K:2*K]
        self.surfaces.w_E = w[2*K:3*K]
        self.surfaces.w_R = w[3*K:4*K]

    def predict(self):
        entries = self.state.last_entries(6)
        if not entries:
            entries = [dict(feel=["neutral"], admire=[], jealous=[], ignore=[], fascinations=[], disappointments=[], values=[], micro_acts=[])]

        z = self.encoder.encode(entries)
        self.surfaces.time_update(alpha=0.005)
        self.kf.predict()
        obs = np.concatenate([self.surfaces.w_A, self.surfaces.w_M, self.surfaces.w_E, self.surfaces.w_R])
        self.kf.update(obs)
        self._unpack_filter_into_weights()

        as_vec = self.surfaces.attractor_shift(z)
        mm_vec = self.surfaces.meaning_centroid_shift(z)
        torsion = self.surfaces.torsion(z)

        E_here = self.surfaces.eval_surface(z, 'E')
        R_here = self.surfaces.eval_surface(z, 'R')
        ew = {"start": "now", "end": "soon"} if E_here > 0 else {}
        rs = {"window": ["soon","later"], "mitigation": "co-facilitate; milestone share"} if R_here > 0.5 else {}

        cards = [
            ForecastCard(type="attractor_shift",
                         payload={"toward": as_vec.tolist(), "first_step": "draft 300w artifact weekly",
                                  "early_signal": "2 unsolicited uses in 4 weeks"}),
            ForecastCard(type="meaning_migration",
                         payload={"direction": mm_vec.tolist(),
                                  "guardrail": "no secret debt; publish honest scope"}),
            ForecastCard(type="elasticity_window", payload=ew),
            ForecastCard(type="rigidity_spike", payload=rs),
            ForecastCard(type="torsion_risk", payload={"value": torsion})
        ]

        explain = PredictExplanation(top_features=["fascinations","ignore","admire","jealous","values"])
        return PredictOutput(cards=cards, explain=explain)
