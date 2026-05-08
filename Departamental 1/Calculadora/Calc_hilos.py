import threading
import time

# Lock para evitar que los mensajes en consola se encimen
print_lock = threading.Lock() # Corregido: Lock() va con 'L' mayúscula

def operaciones_pesada(id_tarea, num1, num2, operador):
    """Simula un cálculo que tarda tiempo en procesarse."""
    with print_lock:
        print(f"\n[Hilo {id_tarea}] Iniciando cálculo: {num1} {operador} {num2} ...")
    
    # Simulamos una carga de trabajo de 3 segundos
    time.sleep(3)
    
    try:
        # Corregida la indentación del bloque if-elif-else
        if operador == '+': 
            resultado = num1 + num2
        elif operador == '-': 
            resultado = num1 - num2
        elif operador == '*': 
            resultado = num1 * num2
        elif operador == '/': 
            resultado = num1 / num2 if num2 != 0 else "Error: Div/0"
        else: 
            resultado = "Operador no válido"
        
        with print_lock:
            print(f"\n[Hilo {id_tarea}] Resultado de {num1} {operador} {num2} = {resultado}")
            print("Siga ingresando datos: ", end="", flush=True)
            
    except Exception as e:
        # Corregida la indentación del except
        with print_lock:
            print(f"\n[Hilo {id_tarea}] Error : {e}")

def menu():
    tarea_count = 0
    print("--- Calculadora Multi-hilo ---") # Corregido: Mukti -> Multi
    print("Las operaciones tardan 3 segundos, pero puedes ingresar varias seguidas")
    print("NOTA: Usa espacios entre los números y el operador (ejemplo: 10 + 5)")
    
    while True:
        try:
            linea = input("\nIngresa la operación o 'Salir': ")
            if linea.lower() == 'salir':
                break
            
            # parsear la entrada simple
            partes = linea.split()
            if len(partes) != 3:
                print("Formato inválido. Usa: Número Operador Número (ejemplo: 10 + 5)")
                continue
                
            n1 = float(partes[0])
            op = partes[1]
            n2 = float(partes[2])
            
            tarea_count += 1
            
            # Creación y lanzamiento del hilo
            hilo = threading.Thread( # Corregido: la variable era thilo pero abajo usabas hilo
                target=operaciones_pesada,
                args=(tarea_count, n1, n2, op),
                daemon=True # El hilo muere si el programa principal se cierra
            )
            hilo.start()
            
        except ValueError:
            print("Error: Asegúrate de ingresar números válidos.")
            
if __name__ == "__main__":
    menu()