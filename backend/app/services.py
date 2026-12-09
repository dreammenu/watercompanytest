from .seed import ASSETS, CUSTOMER, FINANCE
from .models import ScenarioRequest

ACTION={
 "inspect":{"cost_factor":0.003,"condition_delta":-0.05,"pof_factor":0.96,"opex_saving":0.00},
 "maintain":{"cost_factor":0.025,"condition_delta":-0.35,"pof_factor":0.72,"opex_saving":0.04},
 "refurbish":{"cost_factor":0.28,"condition_delta":-1.25,"pof_factor":0.36,"opex_saving":0.13},
 "replace":{"cost_factor":1.0,"condition_delta":-4.0,"pof_factor":0.08,"opex_saving":0.22}}

def forecast_customer(req: ScenarioRequest)->list[dict]:
    rows=[]; pop=CUSTOMER["population"]; pcc=CUSTOMER["per_capita_consumption_lpd"]; base_bill=CUSTOMER["average_bill_gbp"]
    for year in range(1,req.horizon_years+1):
        pop*=1+req.population_growth_pct/100
        climate=1+req.climate_demand_uplift_pct/100*min(1,year/10)
        efficiency=1-req.efficiency_reduction_pct/100*min(1,year/10)
        adjusted_pcc=pcc*climate*efficiency
        total=pop*adjusted_pcc/1_000_000+CUSTOMER["non_household_demand_ml_day"]+CUSTOMER["leakage_ml_day"]*(1-0.012*year)
        bill=base_bill*((1+req.tariff_change_pct/100)**year)*(1.025**year)
        rows.append({"year":2026+year,"population":round(pop),"pcc_lpd":round(adjusted_pcc,1),"distribution_input_ml_day":round(total,1),"average_bill_gbp":round(bill,2),"bill_to_income_pct":round(bill/CUSTOMER["median_disposable_income_gbp"]*100,2),"source_type":"calculated"})
    return rows

def evaluate(req: ScenarioRequest)->dict:
    by_id={a["id"]:a for a in ASSETS}; capex_by_year=[0.0]*req.horizon_years
    risk_before=risk_after=opex_saving=0.0; results=[]
    for item in req.interventions:
        asset=by_id.get(item.asset_id)
        if not asset: continue
        action=ACTION[item.action]; cost=asset["replacement_cost_m"]*action["cost_factor"]
        capex_by_year[item.year-1]+=cost; before=asset["risk_cost_m"]
        after=max(0.001,asset["probability_of_failure"]*action["pof_factor"])*asset["consequence_cost_m"]
        risk_before+=before; risk_after+=after; saving=asset["annual_opex_m"]*action["opex_saving"]; opex_saving+=saving
        results.append({"asset_id":asset["id"],"asset_name":asset["name"],"action":item.action,"year":item.year,"capex_m":round(cost,3),"risk_before_m":round(before,3),"risk_after_m":round(after,3),"annual_opex_saving_m":round(saving,3),"source_type":"calculated"})
    customer=forecast_customer(req)
    base_demand=CUSTOMER["population"]*CUSTOMER["per_capita_consumption_lpd"]/1_000_000+CUSTOMER["non_household_demand_ml_day"]+CUSTOMER["leakage_ml_day"]
    finance=[]; debt=FINANCE["closing_debt_m"]; cumulative_headroom=0.0
    for idx in range(req.horizon_years):
        demand_ratio=customer[idx]["distribution_input_ml_day"]/base_demand
        revenue=FINANCE["revenue_m"]*(1+req.tariff_change_pct/100)**(idx+1)*(1+req.population_growth_pct/100)**(idx+1)
        opex=FINANCE["operating_cost_m"]*(1.025**(idx+1))*(0.62+0.38*demand_ratio)-opex_saving
        capex=capex_by_year[idx]; allowance=min(req.annual_capex_budget_m,FINANCE["regulatory_capex_allowance_m"]*(1.02**idx)); headroom=allowance-capex; cumulative_headroom+=headroom
        cash=max(0,revenue-opex-FINANCE["cash_interest_m"]*(debt/FINANCE["closing_debt_m"])-FINANCE["tax_m"])
        debt+=max(0,capex-cash*0.58)-FINANCE["annual_depreciation_m"]*0.10
        rcv=FINANCE["regulatory_capital_value_m"]+sum(capex_by_year[:idx+1])-FINANCE["annual_depreciation_m"]*(idx+1)
        finance.append({"year":2027+idx,"revenue_m":round(revenue,1),"operating_cost_m":round(opex,1),"scenario_capex_m":round(capex,2),"regulatory_capex_envelope_m":round(allowance,1),"budget_headroom_m":round(headroom,2),"closing_debt_m":round(debt,1),"gearing_pct":round(debt/max(rcv,1)*100,1),"source_type":"calculated"})
    total_capex=sum(capex_by_year); risk_reduction=risk_before-risk_after
    npv_benefit=sum((risk_reduction+opex_saving)/(1.035**y) for y in range(1,req.horizon_years+1)); npv_cost=sum(capex_by_year[y]/(1.035**(y+1)) for y in range(req.horizon_years))
    demand_change=(customer[-1]["distribution_input_ml_day"]/base_demand-1)*100
    return {"name":req.name,"horizon_years":req.horizon_years,"interventions":results,"summary":{"total_capex_m":round(total_capex,2),"annual_risk_reduction_m":round(risk_reduction,2),"annual_opex_saving_m":round(opex_saving,2),"npv_net_value_m":round(npv_benefit-npv_cost,2),"benefit_cost_ratio":round(npv_benefit/npv_cost,2) if npv_cost else None,"cumulative_budget_headroom_m":round(cumulative_headroom,2),"end_gearing_pct":finance[-1]["gearing_pct"],"end_bill_to_income_pct":customer[-1]["bill_to_income_pct"],"end_demand_change_pct":round(demand_change,1),"source_type":"calculated"},"customer_forecast":customer,"finance_forecast":finance,"source_type":"calculated"}
