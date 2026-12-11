from typing import Literal

from pydantic import BaseModel, Field


ActionType = Literal["inspect", "maintain", "refurbish", "replace"]
EventType = Literal[
    "drought", "flood", "heatwave", "energy_shock", "major_failure",
    "financial_shock", "cyber_outage", "supply_chain",
]
GameMode = Literal["guided", "sandbox"]


class Intervention(BaseModel):
    asset_id: str
    action: ActionType
    year: int = Field(default=1, ge=1, le=25)
    priority: int = Field(default=3, ge=1, le=5)


class EventSelection(BaseModel):
    event_type: EventType
    year: int = Field(default=1, ge=1, le=25)
    severity: float = Field(default=1.0, ge=0.25, le=2.0)


class Policies(BaseModel):
    annual_capex_budget_m: float = Field(default=85.0, ge=0, le=500)
    annual_maintenance_budget_m: float = Field(default=34.0, ge=0, le=250)
    compliance_budget_m: float = Field(default=12.0, ge=0, le=100)
    resilience_budget_pct: float = Field(default=12.0, ge=0, le=50)
    inspection_coverage_pct: float = Field(default=20.0, ge=0, le=100)
    leakage_reduction_pct_pa: float = Field(default=1.2, ge=0, le=10)
    demand_management_pct: float = Field(default=5.0, ge=0, le=30)
    environmental_priority_pct: float = Field(default=35.0, ge=0, le=100)
    tariff_change_pct_pa: float = Field(default=0.0, ge=-10, le=20)
    failure_response: Literal["emergency_repair", "isolate_and_reroute", "defer_noncritical"] = "isolate_and_reroute"


class ValueWeights(BaseModel):
    service: float = Field(default=25, ge=0, le=100)
    customer: float = Field(default=20, ge=0, le=100)
    environment: float = Field(default=20, ge=0, le=100)
    finance: float = Field(default=15, ge=0, le=100)
    compliance: float = Field(default=20, ge=0, le=100)


class SimulationRequest(BaseModel):
    name: str = Field(default="Working scenario", min_length=1, max_length=80)
    mode: GameMode = "sandbox"
    challenge_id: str | None = None
    start_year: int = Field(default=2026, ge=2026, le=2050)
    horizon_years: int = Field(default=10, ge=1, le=25)
    random_seed: int = Field(default=55001, ge=0, le=2_147_483_647)
    policies: Policies = Field(default_factory=Policies)
    value_weights: ValueWeights = Field(default_factory=ValueWeights)
    interventions: list[Intervention] = Field(default_factory=list)
    events: list[EventSelection] = Field(default_factory=list)


class ComparisonRequest(BaseModel):
    scenarios: list[SimulationRequest] = Field(min_length=2, max_length=4)
