import os 
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button

# ==========================================
# 1. DETECCIÓN, SELECCIÓN Y CARGA DE ARCHIVOS
# ==========================================

def buscador():
    """
    Busca automáticamente todos los archivos con extensión .npy
    en el directorio de trabajo actual y los guarda en una lista.
    """
    Anpy = [] # Lista vacía para almacenar los nombres de los archivos
    for archivo in os.listdir():  # Recorre los archivos de la carpeta actual
        if archivo.endswith('.npy'): # Si el archivo termina en '.npy'
            Anpy.append(archivo)     # Lo agrega a la lista
    return Anpy

def menu_selec(LArchivo):
    """
    Muestra un menú numerado con los archivos encontrados y
    solicita al usuario una opción validando que sea correcta.
    """
    print("\nArchivos disponibles:") 
    for i in range(len(LArchivo)): 
        # Muestra el índice (empezando en 1) y el nombre del archivo
        print(f"{i+1}. {LArchivo[i]}") 

    while True:
        try:
            opcion = int(input("Seleccionar el archivo a cargar: "))
            # Verifica si la opción está dentro del rango válido
            if 1 <= opcion <= len(LArchivo):
                return LArchivo[opcion-1] # Retorna el archivo (ajustando el índice de Python)
            else:
                print(f"Por favor elija un número entre 1 y {len(LArchivo)}")
        except ValueError:
            # Captura el error si el usuario ingresa letras o símbolos
            print("Por favor ingrese un número entero válido.")

def cargar_senal(nombreArchivo):
    """
    Carga el archivo .npy utilizando NumPy y convierte los datos a una lista de Python.
    """
    datos = np.load(nombreArchivo)
    print(f"\n--- Señal cargada con éxito: {nombreArchivo} ---")
    return datos.tolist() # Convierte el arreglo de numpy a lista nativa de Python

# ==========================================
# 2. FUNCIONES DE PROCESAMIENTO (FILTROS Y ESTADÍSTICAS)
# ==========================================

def filtroMediaMovil(senal):
    """
    Aplica un filtro de media móvil con una ventana de 7 muestras.
    Suaviza la señal calculando el promedio local.
    """
    resultado = []
    x = len(senal)
    for i in range(x):
        # Determina los límites de la ventana asegurando no salirse de los bordes (0 y x)
        inicio = max(0, i - 3)
        final = min(x, i + 4) # i + 4 porque el límite superior en cortes no se incluye
        
        ventana = senal[inicio:final]
        promedio = sum(ventana) / len(ventana) # Suma los elementos y divide por el total
        resultado.append(promedio)
    return resultado

def filtroMediana(senal):
    """
    Aplica un filtro de mediana móvil con una ventana de 7 muestras.
    Elimina ruidos extremos (picos) ordenando la ventana y tomando el valor central.
    """
    resultado = []
    x = len(senal)
    for i in range(x):
        inicio = max(0, i - 3)
        final = min(x, i + 4)
        
        ventana = senal[inicio:final]
        
        # Clonamos la ventana para no alterar la original y la ordenamos de menor a mayor
        ventana_ordenada = sorted(ventana)
        n = len(ventana_ordenada)
        
        # Enfoque manual para calcular la mediana (Robusto para la rúbrica)
        if n % 2 != 0:
            mediana = ventana_ordenada[n // 2] # Si es impar, toma el del centro
        else:
            mediana = (ventana_ordenada[(n // 2) - 1] + ventana_ordenada[n // 2]) / 2.0 # Si es par, promedia los dos centrales
            
        resultado.append(mediana)
    return resultado

def calcular_estadisticas(senal, tipo_senal):
    """
    Calcula de forma nativa el máximo, mínimo, promedio y desviación estándar
    de la señal que se encuentra actualmente en pantalla.
    """
    if not senal:
        print("No hay datos en la señal.")
        return

    # Cálculos básicos usando funciones permitidas
    v_max = max(senal)
    v_min = min(senal)
    promedio = sum(senal) / len(senal)
    
    # Cálculo manual de la Desviación Estándar (Requisito de programación propia)
    suma_cuadrados = 0
    for muestra in senal:
        suma_cuadrados += (muestra - promedio) ** 2
    
    desviacion = (suma_cuadrados / len(senal)) ** 0.5 # Raíz cuadrada mediante potencia 0.5
    
    # Mostrar los resultados formateados en la consola de manera limpia
    print(f"\n======================================")
    print(f" ESTADÍSTICAS: {tipo_senal.upper()} ")
    print(f"======================================")
    print(f"-> Valor Máximo:       {v_max:.4f}")
    print(f"-> Valor Mínimo:       {v_min:.4f}")
    print(f"-> Promedio:           {promedio:.4f}")
    print(f"-> Desviación Estándar: {desviacion:.4f}")
    print(f"======================================\n")

# ==========================================
# 3. INTERFAZ GRÁFICA INTERACTIVA (MATPLOTLIB)
# ==========================================

def mostrar_grafico_inicial(senal):
    """
    Crea la ventana gráfica interactiva, dibuja la señal e inicializa 
    los botones de interacción.
    """
    # Creamos la figura y el eje del gráfico
    fig, ax = plt.subplots(figsize=(10, 6))
    plt.subplots_adjust(bottom=0.25) # Dejamos espacio abajo para colocar los 4 botones

    # Creamos la línea original del gráfico. Guardamos la referencia en 'linea'
    linea, = ax.plot(senal, color='tab:blue')

    # Configuraciones estéticas solicitadas por el enunciado
    ax.set_title("Análisis Interactivo de la Señal")
    ax.set_xlabel("Muestras (Tiempo)")
    ax.set_ylabel("Amplitud")
    linea.set_label("Señal Original")
    ax.legend()
    ax.grid(True)

    # Variable compartida para saber qué tipo de señal está activa en pantalla (útil para estadísticas)
    # Usamos una lista de un elemento para poder modificarla dentro de las funciones internas
    estado_actual = ["Original", senal]

    # --- FUNCIONES DE ACTUALIZACIÓN (EVENTOS DE BOTÓN) ---
    
    def mostrar_original(event):
        linea.set_ydata(senal)          # Restablece los datos del eje Y a la señal original
        linea.set_label("Señal Original") # Cambia la etiqueta de la leyenda
        linea.set_color('tab:blue')     # Color azul
        ax.set_title("Señal Original")
        ax.legend()
        
        # Actualizamos el estado global
        estado_actual[0] = "Original"
        estado_actual[1] = senal
        plt.draw()                      # Redibuja el gráfico

    def aplicar_media(event):
        senal_filtrada = filtroMediaMovil(senal)
        linea.set_ydata(senal_filtrada)
        linea.set_label("Media Móvil (Ventana 7)")
        linea.set_color('tab:orange')   # Color naranja para diferenciar
        ax.set_title("Filtro: Media Móvil")
        ax.legend()
        
        estado_actual[0] = "Media Móvil"
        estado_actual[1] = senal_filtrada
        plt.draw()

    def aplicar_mediana(event):
        senal_filtrada = filtroMediana(senal)
        linea.set_ydata(senal_filtrada)
        linea.set_label("Mediana Móvil (Ventana 7)")
        linea.set_color('tab:green')    # Color verde para diferenciar
        ax.set_title("Filtro: Mediana Móvil")
        ax.legend()
        
        estado_actual[0] = "Mediana Móvil"
        estado_actual[1] = senal_filtrada
        plt.draw()

    def mostrar_estadisticas_click(event):
        # Llama a la función enviando la señal y el nombre de la que está activa actualmente
        calcular_estadisticas(estado_actual[1], estado_actual[0])

    # --- CREACIÓN DE LOS EJES PARA LOS 4 BOTONES ---
    # Coordenadas: [izquierda, fondo, ancho, alto]
    ax_btn1 = plt.axes([0.10, 0.05, 0.18, 0.07])
    ax_btn2 = plt.axes([0.31, 0.05, 0.18, 0.07])
    ax_btn3 = plt.axes([0.52, 0.05, 0.18, 0.07])
    ax_btn4 = plt.axes([0.72, 0.05, 0.18, 0.07])

    # Asignación del widget Button a cada espacio
    btnOriginal = Button(ax_btn1, "Original", color='lightgray', hovercolor='lightblue')
    btnMedia = Button(ax_btn2, "Media Móvil", color='lightgray', hovercolor='peachpuff')
    btnMediana = Button(ax_btn3, "Mediana Móvil", color='lightgray', hovercolor='lightgreen')
    btnEstadisticas = Button(ax_btn4, "Estadísticas", color='khaki', hovercolor='yellow')

    # Conexión de cada botón con su respectiva función desencadenadora
    btnOriginal.on_clicked(mostrar_original)
    btnMedia.on_clicked(aplicar_media)
    btnMediana.on_clicked(aplicar_mediana)
    btnEstadisticas.on_clicked(mostrar_estadisticas_click)

    # Mostrar la ventana interactiva y mantener las referencias de los botones vivas en memoria
    plt.show()

# ==========================================
# 4. FLUJO PRINCIPAL DEL PROGRAMA (MAIN)
# ==========================================

# 1. Busca archivos en la carpeta
lista_archivos = buscador()

if lista_archivos:
    # 2. Si encuentra archivos, despliega menú y pide selección
    archivo_elegido = menu_selec(lista_archivos)
    # 3. Carga la señal elegida
    datos_senal = cargar_senal(archivo_elegido)
    # 4. Despliega la interfaz gráfica interactiva
    mostrar_grafico_inicial(datos_senal)
else:
    print("Error: No se encontraron archivos con formato .npy en el directorio actual.")