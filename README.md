<<<<<<< HEAD
# Splunk SRE Incident Monitoring Lab

A local Splunk Enterprise lab for investigating a simulated production incident
across three APIs. Python generates 3,600 synthetic JSON request events with HTTP
status codes, latency, deployment versions, and error codes.

## Reproduce the lab

1. Run `python3 generate_logs.py` to create `sre-incident.jsonl`.
2. In Splunk Web, use **Settings → Add Data → Upload** and select that file.
3. Choose the `_json` source type and the `main` index.
4. Open **Search & Reporting** and set the time picker to **All time**.

## HTTP 5xx rate by service

```spl
index=main source="*sre-incident.jsonl"
| eval is_5xx=if(status>=500 AND status<600,100,0)
| timechart span=1m avg(is_5xx) by service
```

Save the line chart to **API Reliability Overview** as
**HTTP 5xx Rate by Service (%)**.

## Verified incident results

- Splunk indexed 3,600 events across `orders-api`, `payments-api`, and `inventory-api`.
- `orders-api` reached a 30% HTTP 5xx rate for 15 minutes, then recovered to 0%.
- `payments-api` and `inventory-api` stayed at 0% HTTP 5xx throughout the simulation.

## p95 latency panel

```spl
index=main source="*sre-incident.jsonl"
| timechart span=1m fixedrange=false perc95(latency_ms) by service
```

Save as **p95 Latency by Service (ms)** using a line chart. Verification is pending.
The expected result is an `orders-api` latency spike aligned with the 5xx spike,
followed by a return to baseline.
=======


## Alert backtest

The search flagged five-minute windows with at least 20 requests and an HTTP
5xx rate of 5% or higher. In a historical backtest across 3,600 synthetic
requests, it detected all three incident windows for `orders-api`. Each window
had 30 failures out of 100 requests. The other two services stayed below
the threshold.

![Splunk alert backtest showing three orders-api windows at a 30% error rate](screenshots/alert-backtest.png)

![Splunk dashboard showing the orders API 5xx spike and p95 latency recovery](screenshots/api-reliability-dashboard.png)

>>>>>>> f32d84752a0edcb8c13e62eadf4290e7a1e1d5f7
