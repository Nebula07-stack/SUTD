def calculate_bmi( weight, height):
    height = height/100
    bmi = float(weight/(height**2))
    rounded_bmi = round(bmi, 1)
    return rounded_bmi

print ( calculate_bmi (2.5,50) )
print ( calculate_bmi (50 ,150) )
print ( calculate_bmi (43.5 ,142.3) )