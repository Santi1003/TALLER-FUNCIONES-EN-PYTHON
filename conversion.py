import os
os.system("cls")

def convertir(celsius):
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin

celsius = float(input("Escribe la temperatura en grados celsius"))
fahrenheit, kelvin = convertir(celsius) 

print(f"{celsius} grados Celsius son {fahrenheit} grados Fahrenheit y {kelvin} grados Kelvin")