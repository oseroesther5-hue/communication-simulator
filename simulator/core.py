"""Core communication simulator engine"""
from typing import Dict, List, Optional
from datetime import datetime
import logging
from .node import Node
from .link import Link
from .message import Message

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class CommunicationSimulator:
    """Main communication simulator engine"""

    def __init__(self, verbose: bool = False):
        """
        Initialize the communication simulator.

        Args:
            verbose: Enable detailed logging
        """
        self.nodes: Dict[str, Node] = {}
        self.links: Dict[tuple, Link] = {}
        self.message_log: List[Message] = []
        self.current_time = datetime.now()
        self.verbose = verbose
        self.running = False
        self.simulation_steps = 0

        if verbose:
            logger.setLevel(logging.DEBUG)

    def add_node(self, node: Node) -> None:
        """Add a node to the network"""
        self.nodes[node.node_id] = node
        logger.info(f"Node added: {node.node_id}")

    def remove_node(self, node_id: str) -> bool:
        """Remove a node from the network"""
        if node_id in self.nodes:
            del self.nodes[node_id]
            # Remove all links connected to this node
            links_to_remove = [
                link_key
                for link_key in self.links.keys()
                if link_key[0] == node_id or link_key[1] == node_id
            ]
            for link_key in links_to_remove:
                del self.links[link_key]
            logger.info(f"Node removed: {node_id}")
            return True
        return False

    def create_link(
        self,
        source: Node,
        destination: Node,
        latency: float = 0.0,
        loss_rate: float = 0.0,
        bandwidth: int = 1000,
    ) -> Link:
        """Create a link between two nodes"""
        source_id = source.node_id if isinstance(source, Node) else source
        dest_id = destination.node_id if isinstance(destination, Node) else destination

        if source_id not in self.nodes or dest_id not in self.nodes:
            raise ValueError("Both nodes must exist in the network")

        link = Link(source_id, dest_id, latency, loss_rate, bandwidth)
        self.links[(source_id, dest_id)] = link
        logger.info(f"Link created: {source_id} -> {dest_id}")
        return link

    def send_message(
        self,
        source: Node,
        destination: Node,
        content: str,
        priority: int = 0,
    ) -> Optional[Message]:
        """Send a message from source to destination"""
        source_id = source.node_id if isinstance(source, Node) else source
        dest_id = destination.node_id if isinstance(destination, Node) else destination

        if (source_id, dest_id) not in self.links:
            logger.warning(
                f"No link exists from {source_id} to {dest_id}"
            )
            return None

        message = Message(source_id, dest_id, content, priority)
        link = self.links[(source_id, dest_id)]
        link.transmit_message(message)
        self.message_log.append(message)

        logger.info(
            f"Message sent: {message.message_id} from {source_id} to {dest_id}"
        )
        return message

    def step(self) -> None:
        """Execute one simulation step"""
        self.simulation_steps += 1
        self.current_time = datetime.now()

        # Process all links
        for link in self.links.values():
            deliverable_messages = link.get_deliverable_messages()
            for message in deliverable_messages:
                destination_node = self.nodes.get(message.receiver)
                if destination_node:
                    message.mark_delivered()
                    destination_node.receive_message(message)
                    logger.debug(
                        f"Message delivered: {message.message_id} to {message.receiver}"
                    )

    def run(self, duration: float = None, max_steps: int = None) -> None:
        """Run the simulation"""
        self.running = True
        logger.info("Simulation started")

        try:
            if max_steps:
                for _ in range(max_steps):
                    if not self.running:
                        break
                    self.step()
            else:
                # Default: run until all messages are delivered or lost
                timeout = 100  # max iterations
                while self.running and timeout > 0:
                    self.step()
                    # Check if all messages are delivered
                    if all(
                        msg.status in ["delivered", "failed"]
                        for msg in self.message_log
                    ):
                        break
                    timeout -= 1
        finally:
            self.running = False
            logger.info("Simulation stopped")

    def stop(self) -> None:
        """Stop the simulation"""
        self.running = False
        logger.info("Simulation stop requested")

    def get_statistics(self) -> dict:
        """Get comprehensive simulation statistics"""
        total_messages = len(self.message_log)
        delivered = sum(1 for msg in self.message_log if msg.status == "delivered")
        failed = sum(1 for msg in self.message_log if msg.status == "failed")
        pending = sum(1 for msg in self.message_log if msg.status == "pending")

        latencies = [
            msg.get_latency()
            for msg in self.message_log
            if msg.get_latency() is not None
        ]
        avg_latency = sum(latencies) / len(latencies) if latencies else 0
        max_latency = max(latencies) if latencies else 0
        min_latency = min(latencies) if latencies else 0

        return {
            "simulation_steps": self.simulation_steps,
            "total_messages": total_messages,
            "delivered": delivered,
            "failed": failed,
            "pending": pending,
            "delivery_rate": delivered / total_messages if total_messages > 0 else 0,
            "average_latency": avg_latency,
            "max_latency": max_latency,
            "min_latency": min_latency,
            "total_nodes": len(self.nodes),
            "total_links": len(self.links),
            "link_statistics": [link.get_statistics() for link in self.links.values()],
        }

    def __repr__(self):
        return (
            f"CommunicationSimulator(nodes={len(self.nodes)}, "
            f"links={len(self.links)}, messages={len(self.message_log)})"
        )
