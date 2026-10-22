import math

def decay(a,t):
   x = (math.e**(-a*t))*math.cos(a*t)
   return x

print ( decay(2, 0) )
print ( decay(2, 0.5) )

