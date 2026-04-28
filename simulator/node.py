"""Node class for communication simulator"""
from typing import List, Dict, Any
from datetime import datetime


class Node:
    """Represents a node in the communication network"""

    def __init__(self, node_id: str, capacity: int = 1000):
        """
        Initialize a network node.

        Args:
            node_id: Unique identifier for the node
            capacity: Maximum message capacity
        """
        self.node_id = node_id
        self.capacity = capacity
        self.inbox: List = []
        self.outbox: List = []
        self.message_history: List = []
        self.state: Dict[str, Any] = {}
        self.active = True
        self.created_at = datetime.now()

    def receive_message(self, message):
        """Add a message to the node's inbox"""
        if len(self.inbox) < self.capacity and self.active:
            self.inbox.append(message)
            self.message_history.append(
                {
                    "message_id": message.message_id,
                    "action": "received",
                    "timestamp": datetime.now(),
                }
            )
            return True
        return False

    def send_message(self, message):
        """Add a message to the node's outbox"""
        if self.active:
            self.outbox.append(message)
            self.message_history.append(
                {
                    "message_id": message.message_id,
                    "action": "sent",
                    "timestamp": datetime.now(),
                }
            )
            return True
        return False

    def process_inbox(self) -> List:
        """Process all messages in inbox and return them"""
        messages = self.inbox[:]
        self.inbox.clear()
        return messages

    def get_outbox(self) -> List:
        """Get all messages in outbox"""
        return self.outbox[:]

    def clear_outbox(self):
        """Clear the outbox"""
        self.outbox.clear()

    def deactivate(self):
        """Deactivate the node"""
        self.active = False

    def activate(self):
        """Activate the node"""
        self.active = True

    def __repr__(self):
        return f"Node(id={self.node_id}, active={self.active}, inbox={len(self.inbox)}, outbox={len(self.outbox)})"
