import random

class Network:
    def __init__(self):
        self.nodes = {f"Node-{i}": {"status": "safe"} for i in range(1, 6)}

    def get_status(self):
        return self.nodes

    def compromise_node(self, node):
        self.nodes[node]["status"] = "compromised"

    def secure_node(self, node):
        self.nodes[node]["status"] = "safe"

    def random_node(self):
        return random.choice(list(self.nodes.keys()))
