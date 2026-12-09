from typing import Literal
from pydantic import BaseModel, Field

SourceType = Literal["real", "simulated", "calculated"]

class Intervention(BaseModel):
    asset_id: str
    action: Literal["inspect", "maintain", "refurbish", "replace"]
    year: int = Field(default=1, ge=1, le=25)

class ScenarioRequest(BaseModel):
    name: str = "Working scenario"
    horizon_years: int = Field(default=10, ge=1, le=25)
    annual_capex_budget_m: float = Field(default=85.0, ge=0)
    population_growth_pct: float = Field(default=0.7, ge=-2, le=5)
    climate_demand_uplift_pct: float = Field(default=3.0, ge=-10, le=30)
    efficiency_reduction_pct: float = Field(default=5.0, ge=0, le=30)
    tariff_change_pct: float = Field(default=0.0, ge=-10, le=20)
    interventions: list[Intervention] = Field(default_factory=list)
