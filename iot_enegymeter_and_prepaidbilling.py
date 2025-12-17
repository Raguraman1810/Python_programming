# IoT-Based Energy Meter and Prepaid Billing System (Simulation)

import time

# Initial prepaid balance in units
prepaid_balance = 50  # units of energy
# Energy consumption rate (units per second)
consumption_rate = 1  

print("=== Welcome to Prepaid Energy Meter System ===")
print(f"Initial prepaid balance: {prepaid_balance} units\n")

while prepaid_balance > 0:
    time.sleep(2)  # simulate time passing (2 seconds per cycle)
    
    # Simulate energy consumption
    prepaid_balance -= consumption_rate
    if prepaid_balance < 0:
        prepaid_balance = 0
    
    print(f"Energy consumed: {consumption_rate} units | Remaining balance: {prepaid_balance} units")
    
    # Low balance warning
    if prepaid_balance <= 5 and prepaid_balance > 0:
        print("Warning: Low balance! Please recharge soon.\n")

print("\nPrepaid balance depleted! Electricity supply stopped.")
print("Please recharge to continue using electricity.")
