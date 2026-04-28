import json
from decision_engine.router import decide

with open("alerts/mock_alerts.json") as f:
    alerts = json.load(f)

for alert in alerts:
    print(decide(alert))