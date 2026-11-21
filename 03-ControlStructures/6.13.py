car_speed = int(input("Enter car speed: "))
speed_limit_min = 40
speed_limit_max = 140

if car_speed < speed_limit_min:
    print("Warning: invalid car speed!!")
elif car_speed > 140:
    print("Warning: speed limit exceeded!!")
