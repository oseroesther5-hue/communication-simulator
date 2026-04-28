"""Tests for core simulator"""
import pytest
from simulator import CommunicationSimulator, Node, Message, Link


class TestNode:
    def test_node_creation(self):
        """Test node creation"""
        node = Node("test_node")
        assert node.node_id == "test_node"
        assert node.active is True
        assert len(node.inbox) == 0
        assert len(node.outbox) == 0

    def test_receive_message(self):
        """Test receiving messages"""
        node = Node("receiver")
        msg = Message("sender", "receiver", "Hello")
        result = node.receive_message(msg)
        assert result is True
        assert len(node.inbox) == 1
        assert node.inbox[0] == msg

    def test_send_message(self):
        """Test sending messages"""
        node = Node("sender")
        msg = Message("sender", "receiver", "Hello")
        result = node.send_message(msg)
        assert result is True
        assert len(node.outbox) == 1
        assert node.outbox[0] == msg

    def test_node_deactivation(self):
        """Test node deactivation"""
        node = Node("test_node")
        node.deactivate()
        assert node.active is False
        msg = Message("sender", "test_node", "Hello")
        result = node.receive_message(msg)
        assert result is False
        assert len(node.inbox) == 0


class TestMessage:
    def test_message_creation(self):
        """Test message creation"""
        msg = Message("sender", "receiver", "Hello", priority=1)
        assert msg.sender == "sender"
        assert msg.receiver == "receiver"
        assert msg.content == "Hello"
        assert msg.priority == 1
        assert msg.status == "pending"

    def test_message_delivery(self):
        """Test marking message as delivered"""
        msg = Message("sender", "receiver", "Hello")
        msg.mark_delivered()
        assert msg.status == "delivered"
        assert msg.delivered_at is not None

    def test_message_latency(self):
        """Test message latency calculation"""
        msg = Message("sender", "receiver", "Hello")
        latency_before_delivery = msg.get_latency()
        assert latency_before_delivery is None
        
        msg.mark_delivered()
        latency_after_delivery = msg.get_latency()
        assert latency_after_delivery is not None
        assert latency_after_delivery >= 0


class TestLink:
    def test_link_creation(self):
        """Test link creation"""
        link = Link("node_a", "node_b", latency=0.1, loss_rate=0.01)
        assert link.source == "node_a"
        assert link.destination == "node_b"
        assert link.latency == 0.1
        assert link.loss_rate == 0.01

    def test_link_loss_rate_bounds(self):
        """Test loss rate is bounded between 0 and 1"""
        link1 = Link("a", "b", loss_rate=-0.5)
        assert link1.loss_rate == 0.0
        
        link2 = Link("a", "b", loss_rate=1.5)
        assert link2.loss_rate == 1.0

    def test_message_transmission(self):
        """Test message transmission on link"""
        link = Link("node_a", "node_b", latency=0.1, loss_rate=0.0)
        msg = Message("node_a", "node_b", "Hello")
        link.transmit_message(msg)
        assert link.total_transmitted == 1
        assert len(link.message_queue) == 1


class TestSimulator:
    def test_simulator_creation(self):
        """Test simulator creation"""
        sim = CommunicationSimulator()
        assert len(sim.nodes) == 0
        assert len(sim.links) == 0
        assert len(sim.message_log) == 0

    def test_add_node(self):
        """Test adding nodes to simulator"""
        sim = CommunicationSimulator()
        node = Node("test_node")
        sim.add_node(node)
        assert "test_node" in sim.nodes
        assert sim.nodes["test_node"] == node

    def test_remove_node(self):
        """Test removing nodes from simulator"""
        sim = CommunicationSimulator()
        node = Node("test_node")
        sim.add_node(node)
        result = sim.remove_node("test_node")
        assert result is True
        assert "test_node" not in sim.nodes

    def test_create_link(self):
        """Test creating links between nodes"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        
        link = sim.create_link(node_a, node_b, latency=0.1, loss_rate=0.01)
        assert ("node_a", "node_b") in sim.links
        assert link.latency == 0.1
        assert link.loss_rate == 0.01

    def test_send_message(self):
        """Test sending messages through simulator"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        sim.create_link(node_a, node_b)
        
        msg = sim.send_message(node_a, node_b, "Hello")
        assert msg is not None
        assert len(sim.message_log) == 1
        assert sim.message_log[0] == msg

    def test_send_message_no_link(self):
        """Test sending message without a link"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        
        msg = sim.send_message(node_a, node_b, "Hello")
        assert msg is None

    def test_simulation_step(self):
        """Test simulation step"""
        sim = CommunicationSimulator()
        initial_steps = sim.simulation_steps
        sim.step()
        assert sim.simulation_steps == initial_steps + 1

    def test_get_statistics(self):
        """Test getting statistics"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        
        stats = sim.get_statistics()
        assert "total_messages" in stats
        assert "delivered" in stats
        assert "delivery_rate" in stats
        assert stats["total_messages"] == 0


class TestIntegration:
    def test_simple_communication(self):
        """Test simple end-to-end communication"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        sim.create_link(node_a, node_b, latency=0.01, loss_rate=0.0)
        
        sim.send_message(node_a, node_b, "Hello")
        sim.run(max_steps=100)
        
        stats = sim.get_statistics()
        assert stats["total_messages"] == 1
        assert stats["delivered"] == 1
        assert stats["delivery_rate"] == 1.0

    def test_multiple_messages(self):
        """Test sending multiple messages"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        sim.create_link(node_a, node_b, latency=0.01, loss_rate=0.0)
        
        for i in range(10):
            sim.send_message(node_a, node_b, f"Message {i}")
        
        sim.run(max_steps=200)
        
        stats = sim.get_statistics()
        assert stats["total_messages"] == 10

    def test_network_with_loss(self):
        """Test network with packet loss"""
        sim = CommunicationSimulator()
        node_a = Node("node_a")
        node_b = Node("node_b")
        sim.add_node(node_a)
        sim.add_node(node_b)
        sim.create_link(node_a, node_b, latency=0.01, loss_rate=0.5)
        
        for i in range(100):
            sim.send_message(node_a, node_b, f"Message {i}")
        
        sim.run(max_steps=500)
        
        stats = sim.get_statistics()
        assert stats["total_messages"] == 100
        # With 50% loss, we expect roughly 50 delivered messages
        assert stats["delivery_rate"] < 0.7  # Allow some variance
