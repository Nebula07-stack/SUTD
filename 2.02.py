def position_velocity( vo, t):
    g = 9.81
    position = vo*t - 0.5*g*t**2
    velocity = vo - g*t
    rounded_position = round(position, 3)
    rounded_velocity = round(velocity, 3)
    return rounded_position, rounded_velocity

print(position_velocity(5.0, 0))
print(position_velocity(10.0, 1))
print(position_velocity(5.886, 0.3))
