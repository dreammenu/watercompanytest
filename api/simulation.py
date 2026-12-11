"""
South Weald Water
Simulation Engine v0.6

Deterministic, educational virtual utility simulation.
All values are synthetic and illustrative.
"""

from dataclasses import dataclass, asdict


@dataclass
class SimulationState:
    year: int = 2026
    population: int = 650000
    annual_capex_m: float = 25.0
    annual_opex_m: float = 45.0
    annual_revenue_m: float = 85.0
    debt_m: float = 180.0
    asset_risk_index: float = 100.0
    customer_satisfaction: float = 85.0
    environmental_performance: float = 90.0


class WaterCompanySimulator:

    def __init__(self):
        self.state = SimulationState()
        self.history = [asdict(self.state)]

    def advance_year(
        self,
        maintenance_multiplier=1.0,
        investment_multiplier=1.0,
        population_growth=0.0065
    ):

        state = self.state

        maintenance_multiplier = max(
            0, min(3, float(maintenance_multiplier))
        )

        investment_multiplier = max(
            0, min(5, float(investment_multiplier))
        )

        population_growth = max(
            -0.05, min(0.10, float(population_growth))
        )

        state.year += 1

        state.population = round(
            state.population * (1 + population_growth)
        )

        # Illustrative asset deterioration and investment effects
        deterioration = 0.035

        maintenance_benefit = (
            0.012 * maintenance_multiplier
        )

        investment_benefit = (
            0.018 * investment_multiplier
        )

        state.asset_risk_index = max(
            0,
            state.asset_risk_index * (
                1
                + deterioration
                - maintenance_benefit
                - investment_benefit
            )
        )

        # Illustrative operating expenditure
        state.annual_opex_m = (
            45.0 * maintenance_multiplier
        )

        # Illustrative capital expenditure
        state.annual_capex_m = (
            25.0 * investment_multiplier
        )

        # Revenue grows with population
        state.annual_revenue_m = (
            85.0
            * state.population
            / 650000
        )

        # Simplified financing model
        annual_cash = (
            state.annual_revenue_m
            - state.annual_opex_m
            - state.annual_capex_m
        )

        state.debt_m = max(
            0,
            state.debt_m - annual_cash
        )

        # Illustrative customer and environmental outcomes
        risk_change = (
            state.asset_risk_index - 100
        )

        state.customer_satisfaction = max(
            0,
            min(100, 85 - risk_change * 0.15)
        )

        state.environmental_performance = max(
            0,
            min(100, 90 - risk_change * 0.10)
        )

        snapshot = asdict(state)

        self.history.append(snapshot)

        return snapshot

    def run(self, years=10, **kwargs):

        years = max(1, min(50, int(years)))

        results = []

        for _ in range(years):
            results.append(
                self.advance_year(**kwargs)
            )

        return results

    def reset(self):

        self.state = SimulationState()
        self.history = [asdict(self.state)]

        return asdict(self.state)

    def get_state(self):
        return asdict(self.state)

    def get_history(self):
        return self.history