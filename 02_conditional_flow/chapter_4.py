#smart thermostat
device_status = "active"
temperature = 36

if device_status == "active":
    if temperature > 35:
        print(f"High Temperature")
    else:
        print("Normal Temperature")
else:
    print(f"device is offline")