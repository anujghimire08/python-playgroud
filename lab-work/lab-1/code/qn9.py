units = float(input("Enter units consumed: "))
cost_per_unit = float(input("Enter cost per unit: "))
service_charge = float(input("Enter service charge: "))

electricity_cost = units * cost_per_unit
final_bill = electricity_cost + service_charge

print("Electricity Cost =", electricity_cost)
print("Service Charge =", service_charge)
print("Final Electricity Bill =", final_bill)