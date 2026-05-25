# app/schemas.py

from pydantic import BaseModel
from typing import List

class ClaimInput(BaseModel):
    age: int
    claim_amount: float
    num_prior_claims: int
    provider_risk_score: float
    member_risk_score: float
    procedure_complexity: int
    diagnosis_count: int
    days_since_last_claim: int
    is_emergency: int
    is_out_of_network: int
    claim_duration_days: int

class BatchPredictionRequest(BaseModel):
    records: List[ClaimInput]