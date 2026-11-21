time_24 = input("Enter time (24-hour format): ").strip()
hours_str, minutes_str = time_24.split(":")

hours = int(hours_str)
minutes = int(minutes_str)

period = "am" if hours < 12 else "pm"
hour_12 = hours % 12
if hour_12 == 0:
    hour_12 = 12

print(f"Time in 12-hour format: {hour_12}:{minutes:02d}{period}")