"""
Cloud Monitoring Dashboard
----------------------------
A simulated cloud monitoring tool inspired by AWS CloudWatch.

This script generates sample system metrics (CPU usage, memory usage,
request count, error rate), stores them, and displays a simple
text-based dashboard summarizing system health.

In a real AWS environment, these metrics would be collected automatically
by CloudWatch from services like EC2, Lambda, or RDS. Here, we simulate
that data collection process to demonstrate how monitoring dashboards work.
"""

import random
import time
import json
from datetime import datetime, timedelta


class MonitoringDashboard:
    def __init__(self):
        self.metrics_log = []

    def generate_metric_snapshot(self, timestamp=None):
        """
        Simulate a single snapshot of system metrics.
        In real AWS, this data comes from CloudWatch automatically.
        """
        if timestamp is None:
            timestamp = datetime.now()

        snapshot = {
            "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_usage_percent": round(random.uniform(10, 95), 2),
            "memory_usage_percent": round(random.uniform(20, 90), 2),
            "requests_per_minute": random.randint(50, 500),
            "error_count": random.randint(0, 15),
        }
        return snapshot

    def collect_metrics(self, count=10, interval_minutes=5):
        """Generate a series of metric snapshots over simulated time."""
        base_time = datetime.now()
        for i in range(count):
            timestamp = base_time - timedelta(minutes=interval_minutes * (count - i))
            snapshot = self.generate_metric_snapshot(timestamp)
            self.metrics_log.append(snapshot)
        print(f"Collected {count} metric snapshots.")

    def get_alarm_status(self, snapshot):
        """
        Check metric thresholds and raise alarms, similar to
        AWS CloudWatch Alarms.
        """
        alarms = []
        if snapshot["cpu_usage_percent"] > 80:
            alarms.append("HIGH CPU USAGE")
        if snapshot["memory_usage_percent"] > 85:
            alarms.append("HIGH MEMORY USAGE")
        if snapshot["error_count"] > 10:
            alarms.append("HIGH ERROR RATE")
        return alarms

    def print_dashboard(self):
        """Display a simple text-based dashboard of all collected metrics."""
        if not self.metrics_log:
            print("No metrics collected yet. Run collect_metrics() first.")
            return

        print("\n" + "=" * 70)
        print("CLOUD MONITORING DASHBOARD".center(70))
        print("=" * 70)
        header = f"{'Time':<20}{'CPU %':<10}{'Memory %':<12}{'Requests':<12}{'Errors':<10}"
        print(header)
        print("-" * 70)

        for snap in self.metrics_log:
            print(f"{snap['timestamp']:<20}"
                  f"{snap['cpu_usage_percent']:<10}"
                  f"{snap['memory_usage_percent']:<12}"
                  f"{snap['requests_per_minute']:<12}"
                  f"{snap['error_count']:<10}")

        print("-" * 70)

        # Alarm summary
        print("\nALARM CHECK:")
        any_alarm = False
        for snap in self.metrics_log:
            alarms = self.get_alarm_status(snap)
            if alarms:
                any_alarm = True
                print(f"  [{snap['timestamp']}] {', '.join(alarms)}")
        if not any_alarm:
            print("  All systems normal. No alarms triggered.")

        print("=" * 70)

    def get_summary_stats(self):
        """Calculate average CPU, memory, and total errors across all snapshots."""
        if not self.metrics_log:
            return None

        avg_cpu = sum(s["cpu_usage_percent"] for s in self.metrics_log) / len(self.metrics_log)
        avg_memory = sum(s["memory_usage_percent"] for s in self.metrics_log) / len(self.metrics_log)
        total_errors = sum(s["error_count"] for s in self.metrics_log)
        total_requests = sum(s["requests_per_minute"] for s in self.metrics_log)

        return {
            "average_cpu_percent": round(avg_cpu, 2),
            "average_memory_percent": round(avg_memory, 2),
            "total_errors": total_errors,
            "total_requests": total_requests,
        }

    def export_metrics_json(self, filename="metrics_export.json"):
        """Save collected metrics to a JSON file, similar to exporting CloudWatch logs."""
        with open(filename, "w") as f:
            json.dump(self.metrics_log, f, indent=2)
        print(f"Metrics exported to '{filename}'")


if __name__ == "__main__":
    dashboard = MonitoringDashboard()

    # Simulate collecting metrics every 5 minutes over the last 50 minutes
    dashboard.collect_metrics(count=10, interval_minutes=5)

    # Display the dashboard
    dashboard.print_dashboard()

    # Show summary statistics
    stats = dashboard.get_summary_stats()
    print("\nSUMMARY STATISTICS:")
    print(f"  Average CPU Usage:    {stats['average_cpu_percent']}%")
    print(f"  Average Memory Usage: {stats['average_memory_percent']}%")
    print(f"  Total Requests:       {stats['total_requests']}")
    print(f"  Total Errors:         {stats['total_errors']}")

    # Export to JSON (like exporting CloudWatch logs)
    dashboard.export_metrics_json()
