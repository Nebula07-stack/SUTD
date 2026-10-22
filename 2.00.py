def miles_to_km(distance):
    km = distance/1.609
    return km

miles1 = 200
km1 = miles_to_km(miles1)
print( miles1, "miles is", km1, "kilometres") 
miles2 = 750
km2 = miles_to_km(miles2)
print( miles2, "miles is", km2, "kilometres")