# Communication Simulator

A Python-based communication simulator that models message exchange between network nodes under real-world conditions such as delay, loss, and priority routing. It demonstrates how information flows in distributed systems and explores reliability and efficiency in communication networks.

## Features

- **Real-time Message Delivery**: Event-driven simulation for synchronous message passing
- **Network Conditions**: Simulate latency, packet loss, and bandwidth limitations
- **Priority Routing**: Route messages based on priority levels
- **Node Management**: Add, remove, and configure network nodes dynamically
- **Event Logging**: Comprehensive logging of all communication events
- **Statistics**: Track delivery success rates, latencies, and throughput

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from simulator import CommunicationSimulator, Node

# Create simulator
sim = CommunicationSimulator()

# Create nodes
node_a = Node("node_a")
node_b = Node("node_b")

# Add nodes to simulator
sim.add_node(node_a)
sim.add_node(node_b)

# Create communication link
sim.create_link(node_a, node_b, latency=0.1, loss_rate=0.01)

# Send message
sim.send_message(node_a, node_b, "Hello, World!")

# Run simulation
sim.run()

# View statistics
print(sim.get_statistics())
```

## Directory Structure

```
communication-simulator/
├── simulator/
│   ├── __init__.py
│   ├── core.py              # Core simulator engine
│   ├── node.py              # Node class definitions
│   ├── link.py              # Network link simulation
│   ├── message.py           # Message class
│   └── statistics.py        # Statistics tracking
├── examples/
│   ├── basic_demo.py        # Basic usage example
│   ├── complex_network.py   # Multi-node network
│   └── latency_test.py      # Latency simulation demo
├── tests/
│   ├── test_core.py
│   ├── test_message.py
│   └── test_statistics.py
├── requirements.txt
└── README.md
```

## Documentation

See `docs/` directory for detailed documentation on:
- Simulator API
- Network configuration
- Message protocols
- Performance tuning

## License

MIT License

## Author

oseroesther5-hue
