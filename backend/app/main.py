from datetime import datetime, timezone
from pathlib import Path
import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .models import ScenarioRequest
from .seed import ASSETS, COMPANY, CUSTOMER, EA_FALLBACK_STATIONS, FINANCE
from .services import evaluate

app=FastAPI(title="South Weald Water API",version="0.1.0",description="Virtual water company asset management sandbox")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_methods=["*"],allow_headers=["*"])

@app.get("/api/health")
def health(): return {"status":"ok","version":"0.1.0","time":datetime.now(timezone.utc).isoformat()}
@app.get("/api/company")
def company(): return COMPANY
@app.get("/api/assets")
def assets(asset_type:str|None=None,status:str|None=None):
    rows=[a for a in ASSETS if (not asset_type or a["asset_type"]==asset_type) and (not status or a["status"]==status)]
    return {"items":rows,"count":len(rows),"source_type":"simulated"}
@app.get("/api/assets/geojson")
def assets_geojson(): return {"type":"FeatureCollection","features":[{"type":"Feature","geometry":a["geometry"],"properties":{k:v for k,v in a.items() if k!="geometry"}} for a in ASSETS]}
@app.get("/api/assets/{asset_id}")
def asset(asset_id:str):
    found=next((a for a in ASSETS if a["id"]==asset_id),None)
    if not found: raise HTTPException(404,"Asset not found")
    return found
@app.get("/api/finance/baseline")
def finance(): return FINANCE
@app.get("/api/customers/baseline")
def customers(): return CUSTOMER
@app.get("/api/environment/stations")
async def environment_stations(lat:float=Query(51.05),long:float=Query(0.62),dist:int=Query(70,ge=1,le=100)):
    url="https://environment.data.gov.uk/flood-monitoring/id/stations"
    try:
        async with httpx.AsyncClient(timeout=12,headers={"User-Agent":"South-Weald-Water-Sandbox/0.1"}) as client:
            response=await client.get(url,params={"lat":lat,"long":long,"dist":dist}); response.raise_for_status(); items=response.json().get("items",[])
        stations=[{"stationReference":x.get("stationReference"),"label":x.get("label"),"lat":x.get("lat"),"long":x.get("long"),"riverName":x.get("riverName"),"town":x.get("town"),"source_type":"real","is_cached_example":False} for x in items if x.get("lat") and x.get("long")][:150]
        return {"items":stations,"count":len(stations),"live":True,"source_type":"real","upstream":url}
    except Exception as exc:
        return {"items":EA_FALLBACK_STATIONS,"count":len(EA_FALLBACK_STATIONS),"live":False,"source_type":"real","warning":"Live Environment Agency service unavailable; labelled fallback metadata is shown.","detail":str(exc)[:160],"upstream":url}
@app.post("/api/scenarios/evaluate")
def scenario(req:ScenarioRequest): return evaluate(req)
@app.get("/api/governance/requirements")
def requirements():
    from .seed import REQUIREMENTS
    return {"items":REQUIREMENTS,"disclaimer":"Derived design requirements, not a certification or compliance assessment. ISO 55000:2014 is an overview/principles/terminology document; ISO 55001 contains requirements."}
@app.get("/api/governance/data-dictionary")
def data_dictionary():
    from .seed import DATA_DICTIONARY
    return {"items":DATA_DICTIONARY}
@app.get("/api/governance/regulatory-register")
def regulatory_register():
    from .seed import REGULATORY_REGISTER
    return {"items":REGULATORY_REGISTER,"disclaimer":"Illustrative register only. Applicability and legal obligations require current specialist verification."}

static_dir=Path(__file__).resolve().parents[2]/"public"
if static_dir.exists():
    assets_dir=static_dir/"assets"
    if assets_dir.exists(): app.mount("/assets",StaticFiles(directory=assets_dir),name="static-assets")
    @app.get("/{full_path:path}")
    def spa(full_path:str):
        target=static_dir/full_path
        if target.is_file(): return FileResponse(target)
        return FileResponse(static_dir/"index.html")
