"""Message class for communication simulator"""
import uuid
from typing import Any
from datetime import datetime


class Message:
    """Represents a message in the communication network"""

    def __init__(
        self,
        sender: str,
        receiver: str,
        content: Any,
        priority: int = 0,
        message_id: str = None,
    ):
        """
        Initialize a message.

        Args:
            sender: ID of the sending node
            receiver: ID of the receiving node
            content: Message payload/content
            priority: Priority level (higher = more important)
            message_id: Unique message identifier
        """
        self.sender = sender
        self.receiver = receiver
        self.content = content
        self.priority = priority
        self.message_id = message_id or str(uuid.uuid4())
        self.created_at = datetime.now()
        self.delivered_at = None
        self.status = "pending"  # pending, in_transit, delivered, failed
        self.delivery_attempts = 0

    def mark_delivered(self):
        """Mark the message as delivered"""
        self.status = "delivered"
        self.delivered_at = datetime.now()

    def mark_failed(self):
        """Mark the message as failed"""
        self.status = "failed"

    def get_latency(self) -> float:
        """Calculate message latency in seconds"""
        if self.delivered_at:
            return (self.delivered_at - self.created_at).total_seconds()
        return None

    def __repr__(self):
        return (
            f"Message(id={self.message_id}, "
            f"from={self.sender}, to={self.receiver}, "
            f"priority={self.priority}, status={self.status})"
        )
