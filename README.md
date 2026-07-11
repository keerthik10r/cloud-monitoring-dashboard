# Cloud Monitoring Dashboard

## Intern ID
`CITS6799`

## Project Overview
This project simulates a **cloud monitoring dashboard**, inspired by **AWS CloudWatch**. It generates sample system metrics (CPU usage, memory usage, request counts, and error counts), stores them, checks them against alarm thresholds, and displays a text-based dashboard summarizing system health.

## What is AWS CloudWatch?
CloudWatch is AWS's monitoring and observability service. It automatically collects metrics and logs from AWS resources (EC2 instances, Lambda functions, RDS databases, etc.), lets you set alarms when something goes wrong, and helps visualize system performance over time.

Since we don't have live AWS infrastructure to monitor, this project **simulates** the same concepts using randomly generated data that mimics real system behavior.

## Project Files
| File | Purpose |
|---|---|
| `monitoring_dashboard.py` | Main Python script — generates metrics, checks alarms, displays dashboard |
| `README.md` | This documentation |

## How It Works

```
Metric Collection  -->  Alarm Checking  -->  Dashboard Display  -->  JSON Export
  (simulated)          (threshold rules)      (text-based table)    (like CloudWatch Logs)
```

## Features

1. **Metric Generation** — simulates CPU %, memory %, requests/minute, and error counts over time
2. **Alarm Thresholds** — flags issues automatically:
   - CPU usage above 80% → "HIGH CPU USAGE"
   - Memory usage above 85% → "HIGH MEMORY USAGE"
   - Error count above 10 → "HIGH ERROR RATE"
3. **Dashboard View** — prints a clean table of all metrics collected
4. **Summary Statistics** — calculates averages and totals across the monitoring period
5. **JSON Export** — saves all metrics to a file, similar to exporting CloudWatch logs for later analysis

## How to Run

```
python monitoring_dashboard.py
```

This will:
1. Generate 10 simulated metric snapshots (5 minutes apart)
2. Print a dashboard table
3. Check for alarm conditions
4. Show summary statistics
5. Export everything to `metrics_export.json`

## Example Output
```
======================================================================
                      CLOUD MONITORING DASHBOARD
======================================================================
Time                CPU %     Memory %    Requests    Errors
----------------------------------------------------------------------
2026-07-11 08:26:22 42.89     58.48       314         14
2026-07-11 08:31:22 68.10     62.42       432         14
----------------------------------------------------------------------

ALARM CHECK:
  [2026-07-11 08:26:22] HIGH ERROR RATE
  All systems normal. No alarms triggered.
======================================================================
```

## Key AWS Concepts Demonstrated
- **CloudWatch Metrics** — numeric data points tracked over time (CPU, memory, requests, errors)
- **CloudWatch Alarms** — automatic threshold-based alerting
- **Dashboards** — visual/text summaries of system health
- **Log Export** — saving monitoring data for later review or analysis

## Real AWS Equivalent
In a real AWS setup, this would be done using:
- `boto3.client("cloudwatch").put_metric_data()` — to send custom metrics
- `boto3.client("cloudwatch").put_metric_alarm()` — to configure alarms
- CloudWatch Dashboards (AWS Console) — for visual graphs and widgets

## Notes
This project was built as part of a cloud computing internship to demonstrate practical understanding of cloud monitoring concepts, metric collection, and alarm-based alerting as implemented by AWS CloudWatch.
