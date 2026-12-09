import math
import random
from datetime import date

COMPANY = {
    "id": "sww", "name": "South Weald Water", "strapline": "A fictional integrated water and wastewater company",
    "area": "Kent and East Sussex demonstration area", "customers": 1_180_000, "households": 505_000,
    "population": 1_265_000, "base_year": 2026, "source_type": "simulated",
    "boundary": {"type": "Feature", "properties": {"name": "South Weald Water operating area", "source_type": "simulated"},
                 "geometry": {"type": "Polygon", "coordinates": [[[-0.15,51.35],[0.35,51.52],[0.95,51.45],[1.45,51.20],[1.30,50.85],[0.80,50.72],[0.10,50.75],[-0.20,50.98],[-0.15,51.35]]]}}
}

ASSET_TYPES = {
    "reservoir":{"label":"Reservoir","count":5,"life":100,"cost":95.0,"criticality":5},
    "water_treatment":{"label":"Water treatment works","count":8,"life":60,"cost":48.0,"criticality":5},
    "wastewater_treatment":{"label":"Wastewater treatment works","count":10,"life":55,"cost":42.0,"criticality":5},
    "water_pumping":{"label":"Water pumping station","count":18,"life":35,"cost":4.8,"criticality":4},
    "wastewater_pumping":{"label":"Wastewater pumping station","count":20,"life":30,"cost":3.9,"criticality":4},
    "service_reservoir":{"label":"Service reservoir","count":12,"life":70,"cost":12.5,"criticality":4},
    "water_main":{"label":"Water main segment","count":28,"life":80,"cost":1.25,"criticality":3},
    "sewer":{"label":"Sewer segment","count":28,"life":90,"cost":1.45,"criticality":3},
    "storm_overflow":{"label":"Storm overflow","count":12,"life":45,"cost":2.2,"criticality":5},
}
PLACE_NAMES = ["Ashford","Battle","Bexhill","Canterbury","Cranbrook","Crowborough","Dover","Eastbourne","Faversham","Folkestone","Hastings","Maidstone","Rye","Sevenoaks","Sittingbourne","Tenterden","Tonbridge","Tunbridge Wells","Uckfield","Whitstable"]

def probability_of_failure(age: float, life: float, condition: float) -> float:
    age_factor = age / life
    logistic = 1 / (1 + math.exp(-5.2 * (age_factor - 0.72)))
    condition_factor = max(0, (condition - 1) / 4)
    return round(min(0.95, 0.012 + 0.58 * logistic + 0.28 * condition_factor), 4)

def make_assets() -> list[dict]:
    rng = random.Random(55001); assets=[]; index=1
    for asset_type, spec in ASSET_TYPES.items():
        for _ in range(spec["count"]):
            life=spec["life"]*rng.uniform(0.88,1.12); age=rng.randint(2,int(life*1.08))
            condition=min(5.0,max(1.0,1.0+4.0*(age/life)**1.55+rng.uniform(-0.65,0.55)))
            pof=probability_of_failure(age,life,condition)
            consequence=spec["cost"]*(0.24+spec["criticality"]*0.19)*rng.uniform(0.85,1.25)
            risk=pof*consequence; place=PLACE_NAMES[index%len(PLACE_NAMES)]
            assets.append({
                "id":f"SWW-{index:04d}","name":f"{place} {spec['label']} {index:02d}","asset_type":asset_type,"asset_type_label":spec["label"],
                "commissioned_year":date.today().year-age,"age_years":age,"design_life_years":round(life,1),"condition_score":round(condition,1),
                "criticality_score":spec["criticality"],"replacement_cost_m":round(spec["cost"]*rng.uniform(0.82,1.22),2),
                "annual_opex_m":round(spec["cost"]*rng.uniform(0.012,0.055),3),"probability_of_failure":pof,
                "consequence_cost_m":round(consequence,2),"risk_cost_m":round(risk,3),"remaining_life_years":max(0,round(life-age,1)),
                "status":"poor" if condition>=4 else "watch" if condition>=3 else "serviceable","source_type":"simulated",
                "calculated_fields":["probability_of_failure","risk_cost_m","remaining_life_years","status"],
                "geometry":{"type":"Point","coordinates":[round(rng.uniform(-0.08,1.35),5),round(rng.uniform(50.79,51.42),5)]}
            }); index+=1
    return assets

ASSETS=make_assets()
FINANCE={"base_year":2026,"currency":"GBP","source_type":"simulated","revenue_m":782.0,"household_revenue_m":594.0,"non_household_revenue_m":126.0,"other_revenue_m":62.0,"operating_cost_m":438.0,"baseline_capex_m":246.0,"regulatory_totex_allowance_m":694.0,"regulatory_capex_allowance_m":256.0,"closing_debt_m":2180.0,"average_interest_pct":4.35,"regulatory_capital_value_m":3540.0,"annual_depreciation_m":118.0,"tax_m":21.0,"cash_interest_m":94.8,"dividends_m":36.0}
CUSTOMER={"base_year":2026,"source_type":"simulated","population":1_265_000,"households":505_000,"measured_households_pct":61.0,"per_capita_consumption_lpd":139.0,"non_household_demand_ml_day":47.0,"leakage_ml_day":82.0,"average_bill_gbp":512.0,"median_disposable_income_gbp":28100.0,"water_poverty_pct":9.2,"social_tariff_households":41800,"complaints_per_10k":31.0,"csat_score":78.0,"supply_interruptions_minutes":8.4,"sewer_flooding_incidents":285,"seasonal_factors":[0.91,0.90,0.93,0.97,1.03,1.10,1.15,1.12,1.04,0.97,0.92,0.90]}
EA_FALLBACK_STATIONS=[
 {"stationReference":"E7050","label":"Mock station – River Medway at Teston","lat":51.258,"long":0.444,"riverName":"River Medway","source_type":"real","is_cached_example":True},
 {"stationReference":"E8220","label":"Mock station – River Rother near Udiam","lat":50.935,"long":0.602,"riverName":"River Rother","source_type":"real","is_cached_example":True},
 {"stationReference":"E2043","label":"Mock station – Great Stour near Canterbury","lat":51.281,"long":1.073,"riverName":"Great Stour","source_type":"real","is_cached_example":True}]
REQUIREMENTS=[
 {"id":"AM-001","area":"Context & stakeholders","requirement":"Maintain stakeholder needs, service commitments and value criteria used by scenarios.","evidence":"Stakeholder/value register and approved objectives","basis":"GFMAM Landscape 2024 area 1; ISO 55000 overview","status":"implemented","source_type":"calculated"},
 {"id":"AM-002","area":"Governance","requirement":"Provide decision rights, accountable owners, assurance status and an audit trail for model changes.","evidence":"Role matrix, approvals and model run log","basis":"GFMAM Landscape 2024 area 2; IAM Anatomy governance subjects","status":"designed","source_type":"calculated"},
 {"id":"AM-003","area":"AM planning","requirement":"Link organisational objectives through a SAMP-like strategy layer to asset management plans and interventions.","evidence":"Line-of-sight map and portfolio traceability","basis":"GFMAM Landscape 2024 area 3; IAM Anatomy strategy and planning","status":"implemented","source_type":"calculated"},
 {"id":"AM-004","area":"Leadership & people","requirement":"Assign role ownership and competence needs for decisions, data and delivery.","evidence":"RACI and competence/change plan","basis":"GFMAM Landscape 2024 area 4; IAM Anatomy organisation and people","status":"designed","source_type":"calculated"},
 {"id":"AM-005","area":"Data & information","requirement":"Identify decision-led data requirements and record source, owner, quality, currency and transformation lineage.","evidence":"Data dictionary and provenance controls","basis":"GFMAM Landscape 2024 area 5; IAM Anatomy asset information","status":"implemented","source_type":"calculated"},
 {"id":"AM-006","area":"Delivery","requirement":"Represent lifecycle plans, maintenance, renewal and operational interventions with cost, timing and dependencies.","evidence":"Scenario intervention schedule","basis":"GFMAM Landscape 2024 area 6; IAM Anatomy lifecycle delivery","status":"implemented","source_type":"calculated"},
 {"id":"AM-007","area":"Value realization","requirement":"Compare lifecycle cost, risk, performance, customer, environmental and financial outcomes.","evidence":"Scenario scorecard and benefit tracking","basis":"GFMAM Landscape 2024 area 7; ISO 55000 value principle","status":"implemented","source_type":"calculated"},
 {"id":"AM-008","area":"Change adoption","requirement":"Track awareness, desire, knowledge, ability and reinforcement for material operating-model changes.","evidence":"Change adoption assessment","basis":"ADKAR guidance","status":"designed","source_type":"calculated"}]
DATA_DICTIONARY=[
 {"entity":"Asset","field":"condition_score","definition":"Ordinal representation of observed or simulated condition (1 best; 5 worst).","unit":"score","source":"simulated","owner":"Asset Information Manager","quality_rule":"1 <= value <= 5; assessment date required in production","refresh":"annual"},
 {"entity":"Asset","field":"probability_of_failure","definition":"Modelled annual probability of functional failure.","unit":"probability/year","source":"calculated","owner":"Asset Risk Lead","quality_rule":"0 <= value <= 1; model version and run timestamp","refresh":"per scenario"},
 {"entity":"Asset","field":"risk_cost_m","definition":"Annualised monetised risk proxy: probability multiplied by consequence.","unit":"GBP million/year","source":"calculated","owner":"Investment Planning Lead","quality_rule":"reconciles to probability x consequence","refresh":"per scenario"},
 {"entity":"Environment station","field":"station metadata","definition":"EA flood-monitoring station metadata near the operating area.","unit":"n/a","source":"real","owner":"Data Integration Owner","quality_rule":"API timestamp, upstream URL and fallback flag retained","refresh":"on request"},
 {"entity":"Finance","field":"regulatory_capex_allowance_m","definition":"Fictional annual capex envelope for sandbox constraints; not an Ofwat determination.","unit":"GBP million/year","source":"simulated","owner":"Finance Director","quality_rule":"scenario label must remain visible","refresh":"annual"},
 {"entity":"Customer","field":"per_capita_consumption_lpd","definition":"Average potable consumption per person per day.","unit":"litres/person/day","source":"simulated","owner":"Demand Strategy Lead","quality_rule":"positive; geography and base year recorded","refresh":"annual"}]
REGULATORY_REGISTER=[
 {"topic":"Economic regulation and price controls","body":"Ofwat framework and company-specific determinations","applicability":"likely relevant","verification":"Legal/regulatory owner must verify current instruments and obligations before use"},
 {"topic":"Drinking water quality","body":"Drinking Water Inspectorate and applicable water-quality legislation","applicability":"likely relevant","verification":"Verify current statutory duties, standards and reporting requirements"},
 {"topic":"Environmental permitting and water resources","body":"Environment Agency permits, abstraction, discharge and environmental duties","applicability":"likely relevant","verification":"Verify permits and legislation for the selected geography and activities"},
 {"topic":"Customer service and affordability","body":"Licence conditions, consumer protections and support schemes","applicability":"likely relevant","verification":"Verify current licence, guidance and statutory requirements"},
 {"topic":"Health, safety and resilience","body":"Health and safety, security and resilience frameworks","applicability":"likely relevant","verification":"Specialist review required before asserting obligations"}]
