from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_health_and_assets():
    assert client.get('/').status_code==200
    assert client.get('/api/health').status_code==200
    data=client.get('/api/assets').json()
    assert data['count']==141
    assert all(a['source_type']=='simulated' for a in data['items'])

def test_asset_risk_is_calculated():
    asset=client.get('/api/assets').json()['items'][0]
    assert 'risk_cost_m' in asset['calculated_fields']
    assert 0<=asset['probability_of_failure']<=1

def test_integrated_scenario():
    asset=client.get('/api/assets').json()['items'][0]
    result=client.post('/api/scenarios/evaluate',json={'name':'Test','horizon_years':5,'interventions':[{'asset_id':asset['id'],'action':'replace','year':2}]})
    assert result.status_code==200
    body=result.json(); assert len(body['finance_forecast'])==5; assert body['summary']['total_capex_m']>0
