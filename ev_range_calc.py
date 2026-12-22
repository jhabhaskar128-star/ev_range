def range_calc(battery, consumption, usable_percentage):
    usable_capacity = (usable_percentage / 100) * battery
    return (usable_capacity / consumption) * 1000


try:

    battery = float(input("Enter the battery capacity in kWh: "))
    consumption = float(input("Consumption in Wh/km: "))
    usable_percentage = float(input("Enter the usable battery percentage: "))

except ValueError:
    print("please enter a valid number ")

else:

    if battery > 0 and consumption > 0 and 0 < usable_percentage <= 100:
        print(
            "the range of the vehicle is:",
            round(range_calc(battery, consumption, usable_percentage), 1),
            "km",
        )
    elif usable_percentage <= 0 or usable_percentage > 100:
        print("Please enter a usable battery percentage from 0 to 100.")
    else:
        print("Please enter positive values for battery capacity and consumption.")