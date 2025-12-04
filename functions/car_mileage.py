def calculate_mileage(distance, fuel_used):
    if fuel_used == 0:
        return "Fuel used cannot be zero"
    mileage = distance / fuel_used
    return mileage

# Example
distance = 450
fuel_used = 30
mileage = calculate_mileage(distance, fuel_used)
print("Car Mileage:", mileage, "km/l")
