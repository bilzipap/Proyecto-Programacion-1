import os 
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
import math

def buscador():
    archivos = os.listdir('data') #Variable para ver los archivos dentro de la carpeta 'data'
    Anpy = [] #Lista vacia donde se van a almacenar los Archivos .npy

    for nomArchivo in archivos:  #Variable nomArchivo recorre la carpeta con los archivos
        if nomArchivo.endswith('.npy'): #Si la variable encuentra archivos que terminan en '.npy' los guarda en nuestra lista vacia Anpy
            Anpy.append(nomArchivo)
    return Anpy

def menu_selec(LArchivo): #Creacion de la función para mostrar el menu de selección de archivos
    print("\nArchivos disponibles:") #Imprime un mensaje para mostrar los archivos disponibles
    for i in range(len(LArchivo)): #Recorre la lista de archivos y los muestra con un número para que el usuario pueda elegir
        print(f"{i+1}.{LArchivo[i]}") #Imprime el número y el nombre del archivo 

    while True:
        try:#Bloque try para manejar errores en la entrada del usuario
            opcion = int(input("Seleccionar el archivo a cargar: "))#Pide al usuario que ingrese un número para seleccionar el archivo a cargar y lo convierte a entero

            if 1 <= opcion <= len(LArchivo):#Verifica si la opción ingresada por el usuario es válida (entre 1 y el número de archivos disponibles)
                return LArchivo[opcion-1]#Retorna el nombre del archivo seleccionado por el usuario (restando 1 para ajustar el índice de la lista)
            else:
                print(f"Por favor elija un número entre 1 y {len(LArchivo)}")

        except ValueError:#Si el usuario ingresa un valor que no es un número entero, se captura la excepción ValueError y se muestra un mensaje de error
            print("Por favor ingrese un número entero válido.")

def cargar_senal(nombreArchivo):
    ruta = os.path.join('data', nombreArchivo)
    datos = np.load(ruta)
    print(f"\n--- Señal cargada: {nombreArchivo}")
    return datos.tolist()

def mostrar_grafico_inicial(senal):
    plt.figure(figsize=(10,5))
    plt.plot(senal, label="Señal Original", color="blue")

    plt.title("Análisis de Señal Digital")
    plt.xlabel("Tiempo / Muestras")
    plt.ylabel("Amplitud")
    plt.grid()
    plt.legend()
    
    plt.show()

lista = buscador()

if lista: 
    archivo_elegido = menu_selec(lista)

    datos_senal = cargar_senal(archivo_elegido)

    mostrar_grafico_inicial(datos_senal)
else:
    print("No se encontraron archivos .npy en la carpeta 'data'.")