"""Latency testing and analysis"""
from simulator import CommunicationSimulator, Node
import statistics


def main():
    # Test different latency scenarios
    scenarios = [
        {"name": "Low Latency LAN", "latency": 0.001, "loss_rate": 0.0},
        {"name": "Metro Network", "latency": 0.01, "loss_rate": 0.001},
        {"name": "Long Distance WAN", "latency": 0.1, "loss_rate": 0.01},
        {"name": "High Loss Network", "latency": 0.05, "loss_rate": 0.1},
    ]

    results = []

    for scenario in scenarios:
        print(f"\n{'='*60}")
        print(f"Scenario: {scenario['name']}")
        print(f"Latency: {scenario['latency']*1000:.1f}ms, Loss: {scenario['loss_rate']*100:.1f}%")
        print("="*60)

        # Create simulator
        sim = CommunicationSimulator(verbose=False)

        # Create two nodes
        node_a = Node("sender")
        node_b = Node("receiver")
        sim.add_node(node_a)
        sim.add_node(node_b)

        # Create link with test parameters
        sim.create_link(
            node_a, node_b, scenario["latency"], scenario["loss_rate"]
        )

        # Send multiple messages
        num_messages = 100
        print(f"\nSending {num_messages} messages...")
        for i in range(num_messages):
            sim.send_message(node_a, node_b, f"Message {i}")

        # Run simulation
        sim.run(max_steps=1000)

        # Collect statistics
        stats = sim.get_statistics()
        latencies = [
            msg.get_latency()
            for msg in sim.message_log
            if msg.get_latency() is not None
        ]

        results.append(
            {
                "scenario": scenario["name"],
                "delivery_rate": stats["delivery_rate"],
                "avg_latency": stats["average_latency"],
                "min_latency": stats["min_latency"],
                "max_latency": stats["max_latency"],
                "delivered": stats["delivered"],
                "failed": stats["failed"],
            }
        )

        # Print results
        print(f"\nResults:")
        print(f"  Delivery Rate: {stats['delivery_rate']:.2%}")
        print(f"  Messages Delivered: {stats['delivered']}/{stats['total_messages']}")
        print(f"  Average Latency: {stats['average_latency']*1000:.2f}ms")
        print(f"  Min Latency: {stats['min_latency']*1000:.2f}ms")
        print(f"  Max Latency: {stats['max_latency']*1000:.2f}ms")
        if latencies:
            print(f"  Latency Std Dev: {statistics.stdev(latencies)*1000:.2f}ms")

    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print("="*60)
    print(
        f"{'Scenario':<25} {'Delivery Rate':<15} {'Avg Latency':<15}"
    )
    print("-" * 55)
    for result in results:
        print(
            f"{result['scenario']:<25} {result['delivery_rate']:<14.2%} {result['avg_latency']*1000:<14.2f}ms"
        )


if __name__ == "__main__":
    main()
