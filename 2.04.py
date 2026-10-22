def describe_bmi(bmi):
    if( bmi >= 27.5):
        return 'high risk'
    elif( 23 <= bmi < 27.5): 
        return 'moderate risk'
    elif( 18.5 <= bmi < 23):
        return 'low risk'
    else:
        return 'nutritional deficiency'

print(describe_bmi(18))
print(describe_bmi(20)) 
print(describe_bmi(24))
print(describe_bmi(27.5)) 