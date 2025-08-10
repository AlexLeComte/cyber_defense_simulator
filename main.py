import threading
import time
from src.network import Network
from src.attacks import AttackSimulator
from src.defense import DefenseSystem

def main():
    print("=== Cyber Defense Simulator ===")
    network = Network()
    defense = DefenseSystem(network)
    attacker = AttackSimulator(network)

    attack_thread = threading.Thread(target=attacker.run_attacks, daemon=True)
    defense_thread = threading.Thread(target=defense.monitor_network, daemon=True)

    attack_thread.start()
    defense_thread.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nSimulation stopped.")

if __name__ == "__main__":
    main()
