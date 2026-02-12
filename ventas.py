import os
os.system("cls")

lista = [1200, 850, 1020, 2100, 1750, 980]

def venta_mayor(lista):
    mayor = max(lista)
    return mayor
print(f"La venta mayor es: {venta_mayor(lista)}")
    
def venta_menor(lista):
    menor = min(lista)
    return menor
print(f"La venta menor es: {venta_menor(lista)}")

def prom(lista):
    promedio = len(lista) / sum(lista)
    return promedio
print(f"El promedio de ventas es: {prom(lista)}")