"""Basic demonstration of communication simulator"""
from simulator import CommunicationSimulator, Node


def main():
    # Create simulator
    sim = CommunicationSimulator(verbose=True)

    # Create nodes
    node_a = Node("node_a")
    node_b = Node("node_b")
    node_c = Node("node_c")

    # Add nodes to simulator
    sim.add_node(node_a)
    sim.add_node(node_b)
    sim.add_node(node_c)

    # Create communication links with different characteristics
    sim.create_link(node_a, node_b, latency=0.05, loss_rate=0.01)  # 50ms, 1% loss
    sim.create_link(node_b, node_c, latency=0.1, loss_rate=0.05)   # 100ms, 5% loss
    sim.create_link(node_c, node_a, latency=0.02, loss_rate=0.0)   # 20ms, no loss

    # Send messages
    print("\n=== Sending Messages ===")
    sim.send_message(node_a, node_b, "Hello from A to B", priority=1)
    sim.send_message(node_b, node_c, "Hello from B to C", priority=2)
    sim.send_message(node_c, node_a, "Hello from C to A", priority=0)
    sim.send_message(node_a, node_b, "Another message from A to B", priority=1)

    # Run simulation
    print("\n=== Running Simulation ===")
    sim.run(max_steps=100)

    # Display statistics
    print("\n=== Simulation Statistics ===")
    stats = sim.get_statistics()
    print(f"Total Messages: {stats['total_messages']}")
    print(f"Delivered: {stats['delivered']}")
    print(f"Failed: {stats['failed']}")
    print(f"Pending: {stats['pending']}")
    print(f"Delivery Rate: {stats['delivery_rate']:.2%}")
    print(f"Average Latency: {stats['average_latency']:.4f}s")
    print(f"Min Latency: {stats['min_latency']:.4f}s")
    print(f"Max Latency: {stats['max_latency']:.4f}s")

    print("\n=== Link Statistics ===")
    for link_stat in stats["link_statistics"]:
        print(
            f"{link_stat['source']} -> {link_stat['destination']}: "
            f"Transmitted={link_stat['total_transmitted']}, "
            f"Delivered={link_stat['total_delivered']}, "
            f"Lost={link_stat['total_lost']}"
        )

    print("\n=== Received Messages ===")
    for node in [node_a, node_b, node_c]:
        print(f"\n{node.node_id}:")
        for msg in node.message_history:
            print(f"  - {msg['action']}: {msg['message_id']} at {msg['timestamp']}")


if __name__ == "__main__":
    main()
