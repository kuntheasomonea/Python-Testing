total_distance = float(input("Enter the Total distance of your trip (in km):"))
kpl = float(input("Enter your car's average kilometers per liter (KPL):"))
fuel_price= float(input("Enter the price per liter:"))

liters_needed = total_distance / kpl
total_cost = liters_needed * fuel_price

print("\n=== Road Trip Summary ===")
print(f"Total distance: {total_distance} km")
print(f"Fuel efficiency: {kpl} km/l")
print(f"Fuel price: {fuel_price} per liter")
print(f"Liters needed: {round(liters_needed, 2)} liters")
print(f"Total estimated cost: {round(total_cost, 2)}")