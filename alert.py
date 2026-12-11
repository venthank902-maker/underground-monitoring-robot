def check_alert(temperature, humidity, gas_level):

    if temperature > 40:
        print("WARNING: High Temperature!")

    elif humidity > 80:
        print("WARNING: High Humidity!")

    elif gas_level > 70:
        print("DANGER: High Gas Level!")

    else:
        print("Environment Status: NORMAL")