#assigment: Temperature conversion F or C.
#Autor: Harrydson Zambrano
#how ask the user temperature.
while True:  # keep the program running till exit or write wrong STR
    temp = (float(input("Enter the temperature Value: ")))
#how ask about ask the user temperature can use C or F.
    val = (input("Enter the Unity (F for Fahrenheit or C for Celsius):"))
#how make the conversion on user choice.
    if val == "C" or val == "c":
        temp = round((temp - 32) / 1.8, 2)
        #how make round works in base on formula temp save the formula
        print(f"The temperature in Celsius is: {temp}°C.")
    elif val == "F" or val == "f":
        temp = round((temp * 1.8) + 32, 2)
        #how make round works in base on formula using different math simbols
        print(f"The temperature in Fahrenheit is: {temp}°F.")
    else:
        #if the user use invalid input val help to show what is wrong
        print(f" Invalid input: {val}\n"f" Insert the right value!  Please enter 'F' or 'C' for conversion.")
        break
