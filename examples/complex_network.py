"""Complex network topology demonstration"""
from simulator import CommunicationSimulator, Node


def main():
    # Create simulator
    sim = CommunicationSimulator(verbose=False)

    # Create a mesh network with 5 nodes
    print("=== Creating Mesh Network ===")
    nodes = {}
    for i in range(1, 6):
        node = Node(f"node_{i}")
        nodes[f"node_{i}"] = node
        sim.add_node(node)
        print(f"Created {node.node_id}")

    # Create links in a mesh topology
    print("\n=== Creating Links ===")
    node_ids = list(nodes.keys())
    for i, source_id in enumerate(node_ids):
        for dest_id in node_ids[i + 1 :]:
            latency = 0.01 * (i + 1)  # Varying latency
            loss_rate = 0.01 * (i + 1)  # Varying loss rate
            sim.create_link(nodes[source_id], nodes[dest_id], latency, loss_rate)
            sim.create_link(nodes[dest_id], nodes[source_id], latency, loss_rate)
            print(f"Link: {source_id} <-> {dest_id} (latency={latency}s, loss={loss_rate*100:.1f}%)")

    # Send messages across the network
    print("\n=== Sending Messages ===")
    messages_sent = 0
    for i, source_id in enumerate(node_ids):
        for dest_id in node_ids[i + 1 :]:
            msg = sim.send_message(
                nodes[source_id],
                nodes[dest_id],
                f"Data from {source_id} to {dest_id}",
                priority=i,
            )
            if msg:
                messages_sent += 1
                print(f"Message {msg.message_id}: {source_id} -> {dest_id}")

    print(f"\nTotal messages sent: {messages_sent}")

    # Run simulation
    print("\n=== Running Simulation ===")
    sim.run(max_steps=200)

    # Display statistics
    print("\n=== Overall Statistics ===")
    stats = sim.get_statistics()
    print(f"Total Messages: {stats['total_messages']}")
    print(f"Delivered: {stats['delivered']}")
    print(f"Failed: {stats['failed']}")
    print(f"Delivery Rate: {stats['delivery_rate']:.2%}")
    print(f"Average Latency: {stats['average_latency']:.6f}s")
    print(f"Simulation Steps: {stats['simulation_steps']}")

    print("\n=== Per-Link Statistics ===")
    for link_stat in sorted(stats["link_statistics"], key=lambda x: (x["source"], x["destination"])):
        actual_loss = link_stat["actual_loss_rate"]
        print(
            f"{link_stat['source']} -> {link_stat['destination']}: "
            f"Delivered={link_stat['total_delivered']}/{link_stat['total_transmitted']} "
            f"(actual loss={actual_loss:.2%})"
        )


if __name__ == "__main__":
    main()
