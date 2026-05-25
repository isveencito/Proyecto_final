#Libreria
import pandas as pd
import matplotlib.pyplot as plt
#Archivo
data = pd.read_csv("")
#(por si no encuentra el archivo, parte hecha con IA)
try:
    data = pd.read_csv("")

    print(data)

except:
    print("Error al cargar el archivo")
#Menu
while True:

    print("\n========== MENU ==========")
    print("1. Mostrar datos")
    print("2. Mostrar columnas")
    print("3. Buscar dato")
    print("4. Agregar dato")
    print("5. Editar dato")
    print("6. Eliminar dato")
    print("7. Estadísticas")
    print("8. Graficar")
    print("9. Guardar cambios")
    print("10. Salir")
#opcion
#mostrar datos
if option == "1":
    print(data)
#mostrar columnas
elif option == "2":
    print(data.columns)
#buscar dato
elif option == "3":
    search_value = input("Ingrese el valor a buscar: ")
    result = data[data.apply(lambda row: row.astype(str).str.contains(search_value).any(), axis=1)]
    print(result)
#agregar dato
elif option == "4":
    new_data = {}
    for column in data.columns:
        new_data[column] = input(f"Ingrese el valor para {column}: ")
    data = data.append(new_data, ignore_index=True)
    print("Dato agregado exitosamente.")
#editar dato (Hecho con Ia)
elif option == "5":
    index = int(input("Ingrese el índice del dato a editar: "))
    if 0 <= index < len(data):
        for column in data.columns:
            new_value = input(f"Ingrese el nuevo valor para {column} (actual: {data.at[index, column]}): ")
            if new_value:
                data.at[index, column] = new_value
        print("Dato editado exitosamente.")
    else:
        print("Índice fuera de rango.")
#eliminar dato
elif option == "6":
    index = int(input("Ingrese el índice del dato a eliminar: "))
    if 0 <= index < len(data):
        data = data.drop(index).reset_index(drop=True)
        print("Dato eliminado exitosamente.")
    else:
        print("Índice fuera de rango.")
#estadisticas
elif option == "7":
    print(data.describe()) 
#graficar 
elif option == "8": 
    column_x = input("Ingrese el nombre de la columna para el eje X: ")
    column_y = input("Ingrese el nombre de la columna para el eje Y: ")
    if column_x in data.columns and column_y in data.columns:
        plt.scatter(data[column_x], data[column_y])
        plt.xlabel(column_x)
        plt.ylabel(column_y)
        plt.title(f"Gráfico de {column_x} vs {column_y}")
        plt.show()
    else:
        print("Columnas no encontradas.")
#guardar cambios
elif option == "9":
    data.to_csv("datos_modificados.csv", index=False)
    print("Cambios guardados en 'datos_modificados.csv'.")
#salir
elif option == "10":
    print("Saliendo del programa.")
    break





