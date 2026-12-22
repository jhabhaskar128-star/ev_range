cars = {
    
     "tata nexon creative +mr" : {
       "battery_kwh" : 30,
        "claimed_km" : 275,
        "tested_km" : 208
        },
     
     "tata nexon fearless 45" : {
        "battery_kwh" : 45,
        "claimed_km" : 489,
        "tested_km" : None
        },
     
     "tata nexon empowered A 45"  : {
         "battery_kwh" : 45,
         "claimed_km" : 489,
         "tested_km" : None
     },
     
     "tata tiago smart 19" : {
         "battery_kwh" : 19.2,
         "claimed_km" : 226,
         "tested_km" : None
     },
     
     "tata tiago pure + 19" : {
         "battery_kwh" : 19.2,
         "claimed_km" : 226,
         "tested_km" : None
     },
     
     "tata tiago creative plus 24" : {
         "battery_kwh": 24,
         "claimed_km" : 285,
         "tested_km" : 187
     },
     
     "mg hector tomahawk ev" : {
         "battery_kwh" : 69.2,
         "claimed_km" : 517,
         "tested_km" : None # Autocar's 495 km figure unverified
     },
    
}


def analyze_cars(data):
    consumption = (data["battery_kwh"] * 1000) / data["claimed_km"]
    if data["tested_km"] is None:
        return None, consumption
    else:
     Gap = (data["claimed_km"] - data["tested_km"])/data["claimed_km"] * 100
   
     return Gap,consumption  
       
       
       
       
for cars_name, cars_data in cars.items():
    print("Car Name :" , cars_name)
    print("battery :" , cars_data["battery_kwh"] , "kWh")
    print('claimed :', cars_data["claimed_km"] , "km")
    if cars_data["tested_km"] is None:
        print('tested : N/A')
    else:
     print('tested :' , cars_data["tested_km"] , "km")
    gap, consumption = analyze_cars(cars_data)
    print('consumption :' , round(consumption,1) , "Wh/km ")
    if gap is None:
            print("gap : N/A")
    else:
         print("gap :" , round(gap , 1), '%')
    print()