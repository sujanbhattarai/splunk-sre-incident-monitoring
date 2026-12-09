import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

rng = random.Random(42)
start = datetime.now(timezone.utc).replace(second=0, microsecond=0)
start -= timedelta(minutes=60)
services = ("orders-api", "payments-api", "inventory-api")
output = Path(__file__).with_name("sre-incident.jsonl")

with output.open("w", encoding="utf-8") as logs:
    for minute in range(60):
        for service in services:
            incident = service == "orders-api" and 25 <= minute < 40

            for request in range(20):
                failed = incident and request < 6
                timestamp = start + timedelta(minutes=minute, seconds=request * 3)

                event = {
                    "timestamp": timestamp.isoformat(),
                    "request_id": f"{service}-{minute}-{request}",
                    "service": service,
                    "status": 504 if failed else 200,
                    "latency_ms": rng.randint(1200, 1800) if failed else rng.randint(40, 240),
                    "deployment": "v2" if incident else "v1",
                    "error_code": "DB_POOL_TIMEOUT" if failed else "NONE",
                }
                logs.write(json.dumps(event) + "\n")

print(f"Created {output.name}")
