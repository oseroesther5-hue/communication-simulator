"""Network link class for communication simulator"""
import random
from typing import Optional
from datetime import datetime, timedelta


class Link:
    """Represents a network link between two nodes"""

    def __init__(
        self,
        source: str,
        destination: str,
        latency: float = 0.0,
        loss_rate: float = 0.0,
        bandwidth: int = 1000,
    ):
        """
        Initialize a network link.

        Args:
            source: Source node ID
            destination: Destination node ID
            latency: Message latency in seconds
            loss_rate: Packet loss rate (0.0 to 1.0)
            bandwidth: Link bandwidth in messages per second
        """
        self.source = source
        self.destination = destination
        self.latency = latency
        self.loss_rate = max(0.0, min(1.0, loss_rate))
        self.bandwidth = bandwidth
        self.message_queue = []
        self.total_transmitted = 0
        self.total_lost = 0
        self.created_at = datetime.now()

    def should_deliver(self) -> bool:
        """Determine if a message should be delivered based on loss rate"""
        return random.random() > self.loss_rate

    def get_delivery_time(self) -> datetime:
        """Calculate when a message will be delivered"""
        # Add some randomness to latency (±10%)
        jitter = self.latency * 0.1
        actual_latency = self.latency + random.uniform(-jitter, jitter)
        return datetime.now() + timedelta(seconds=actual_latency)

    def transmit_message(self, message):
        """Queue a message for transmission"""
        self.message_queue.append(
            {
                "message": message,
                "delivery_time": self.get_delivery_time(),
                "lost": not self.should_deliver(),
            }
        )
        self.total_transmitted += 1

    def get_deliverable_messages(self) -> list:
        """Get messages that are ready for delivery"""
        now = datetime.now()
        deliverable = []
        remaining = []

        for item in self.message_queue:
            if now >= item["delivery_time"]:
                if item["lost"]:
                    self.total_lost += 1
                else:
                    deliverable.append(item["message"])
            else:
                remaining.append(item)

        self.message_queue = remaining
        return deliverable

    def get_statistics(self) -> dict:
        """Get link statistics"""
        total = self.total_transmitted
        delivered = total - self.total_lost if total > 0 else 0
        return {
            "source": self.source,
            "destination": self.destination,
            "total_transmitted": total,
            "total_delivered": delivered,
            "total_lost": self.total_lost,
            "loss_rate": self.loss_rate,
            "actual_loss_rate": self.total_lost / total if total > 0 else 0,
            "latency": self.latency,
            "bandwidth": self.bandwidth,
        }

    def __repr__(self):
        return (
            f"Link({self.source}->{self.destination}, "
            f"latency={self.latency}s, loss={self.loss_rate*100:.1f}%)"
        )
