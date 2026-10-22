def largest_area(s,u,v):
    if (s < 0 or u < 0 or v < 0):
        return None
    elif ( u > s or v > s):
        return None
    else:
        area = max((s-u)*(s-v), u*v)
        return float(area)
    
result = largest_area(10, 3, 4)
print(result)
result = largest_area(10, 11, 4)
print(result)
result = largest_area(-10, 3, 4)
print(result)
result = largest_area(10, 9, 9)
print(result)