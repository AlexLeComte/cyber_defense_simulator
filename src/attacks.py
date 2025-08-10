import time
import random

class AttackSimulator:
    def __init__(self, network):
        self.network = network

    def run_attacks(self):
        while True:
            node = self.network.random_node()
            print(f"[ATTACK] Attempting to compromise {node}...")
            self.network.compromise_node(node)
            time.sleep(random.uniform(1.5, 3.5))
