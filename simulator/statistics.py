"""Statistics tracking for communication simulator"""
from typing import List, Dict
from collections import defaultdict
from datetime import datetime


class SimulationStatistics:
    """Tracks and analyzes simulation statistics"""

    def __init__(self):
        self.message_latencies: List[float] = []
        self.node_stats: Dict[str, Dict] = defaultdict(lambda: {
            "sent": 0,
            "received": 0,
            "failed": 0,
        })
        self.link_stats: Dict[tuple, Dict] = {}
        self.timestamp = datetime.now()

    def record_message_delivered(self, sender: str, receiver: str, latency: float):
        """Record a successfully delivered message"""
        self.message_latencies.append(latency)
        self.node_stats[sender]["sent"] += 1
        self.node_stats[receiver]["received"] += 1

    def record_message_failed(self, sender: str, receiver: str):
        """Record a failed message"""
        self.node_stats[sender]["sent"] += 1
        self.node_stats[receiver]["failed"] += 1

    def get_average_latency(self) -> float:
        """Get average message latency"""
        if not self.message_latencies:
            return 0.0
        return sum(self.message_latencies) / len(self.message_latencies)

    def get_percentile_latency(self, percentile: int) -> float:
        """Get latency at a specific percentile"""
        if not self.message_latencies:
            return 0.0
        sorted_latencies = sorted(self.message_latencies)
        index = int(len(sorted_latencies) * (percentile / 100))
        return sorted_latencies[min(index, len(sorted_latencies) - 1)]

    def get_summary(self) -> Dict:
        """Get summary statistics"""
        total_latencies = len(self.message_latencies)
        return {
            "total_messages": total_latencies,
            "average_latency": self.get_average_latency(),
            "p50_latency": self.get_percentile_latency(50),
            "p95_latency": self.get_percentile_latency(95),
            "p99_latency": self.get_percentile_latency(99),
            "min_latency": min(self.message_latencies) if self.message_latencies else 0,
            "max_latency": max(self.message_latencies) if self.message_latencies else 0,
            "node_statistics": dict(self.node_stats),
        }
