import time

class DefenseSystem:
    def __init__(self, network):
        self.network = network

    def monitor_network(self):
        while True:
            for node, status in self.network.get_status().items():
                if status["status"] == "compromised":
                    print(f"[DEFENSE] Securing {node}...")
                    self.network.secure_node(node)
            time.sleep(1)
