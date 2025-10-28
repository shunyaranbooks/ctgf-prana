from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class IngestInput(BaseModel):
    feel: List[str] = Field(default=[])
    energy: Optional[float] = None
    sleep_h: Optional[float] = None
    admire: List[str] = Field(default=[])
    jealous: List[str] = Field(default=[])
    ignore: List[str] = Field(default=[])
    fascinations: List[str] = Field(default=[])
    disappointments: List[str] = Field(default=[])
    values: List[str] = Field(default=[])
    micro_acts: List[str] = Field(default=[])
    context: Dict[str, Any] = Field(default_factory=dict)

class ForecastCard(BaseModel):
    type: str
    payload: Dict[str, Any]

class PredictExplanation(BaseModel):
    top_features: List[str] = []

class PredictOutput(BaseModel):
    cards: List[ForecastCard]
    explain: PredictExplanation

class UpdateInput(BaseModel):
    early_signal: str
    observed: int
    notes: Optional[str] = None
