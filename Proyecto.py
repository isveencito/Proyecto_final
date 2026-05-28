import os
import pandas as pd
import matplotlib.pyplot as plt


# 1. Base de datos
ruta_csv = r""
ruta_csv_anterior = r""

# Cargar la base de datos principal (parte hecha con ia)
try:
    if os.path.exists(ruta_csv):
        # sep='\t' asegura que lea los miles de datos de GBIF correctamente
        data = pd.read_csv(ruta_csv, sep='\t', encoding="utf-8")
        print(f" Base de datos principal cargada. Registros: {len(data)}")
    else:
        print("⚠️ No se encontró el archivo principal. Inicializando vacío.")
        data = pd.DataFrame()
except Exception as e:
    print(f" Error al cargar el archivo principal: {e}")
    data = pd.DataFrame()

# =====================================================================
# 2. MENÚ PRINCIPAL
# =====================================================================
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
    #(Parte hecha con IA)
    print("11. Comparar con base de datos anterior 📊") # <--- AGREGAMOS ESTO AL MENÚ

    option = input("Seleccione una opción: ").strip()
#mostrar datos
    if option == "1":
        if data.empty:
            print("El DataFrame está vacío.")
        else:
            print("\n", data)
#  Mostrar los nombres de las columnas
    elif option == "2":
        if data.empty:
            print("No hay columnas disponibles.")
        else:
            print("\nColumnas del archivo:", list(data.columns))

    # Buscar coincidencia en cualquier celda
    elif option == "3":
        if data.empty:
            print("No hay datos cargados para buscar.")
            continue
        search_value = input("Ingrese el valor a buscar: ")
        # Convierte todo a texto para buscar de forma segura (ideal para los códigos de dataset_key)
        result = data[data.apply(lambda row: row.astype(str).str.contains(search_value, case=False).any(), axis=1)]
        if result.empty:
            print("No se encontraron coincidencias.")
        else:
            print("\nResultados encontrados:\n", result)

    # Agregar una nueva fila
    elif option == "4":
        if data.empty:
            print("El DataFrame está vacío. No se pueden deducir las columnas para agregar datos.")
            continue
        new_data = {}
        for column in data.columns:
            new_data[column] = input(f"Ingrese el valor para {column}: ")
        
        data = pd.concat([data, pd.DataFrame([new_data])], ignore_index=True)
        print("Dato agregado exitosamente en memoria (Recuerde usar la opción 9 para guardar).")

    #  Editar una fila mediante su índice numérico (parte hecha con IA))
    elif option == "5":
        if data.empty:
            print("No hay datos para editar.")
            continue
        try:
            index = int(input("Ingrese el índice de la fila a editar: "))
            if 0 <= index < len(data):
                for column in data.columns:
                    new_value = input(f"Nuevo valor para {column} (Actual: {data.at[index, column]}): ")
                    if new_value:  # Si presiona Enter sin escribir, conserva el valor original
                        data.at[index, column] = new_value
                print("Fila editada exitosamente en memoria.")
            else:
                print("Índice fuera de rango.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

    #  Eliminar una fila mediante su índice numérico
    elif option == "6":
        if data.empty:
            print("No hay datos para eliminar.")
            continue
        try:
            index = int(input("Ingrese el índice de la fila a eliminar: "))
            if 0 <= index < len(data):
                data = data.drop(index).reset_index(drop=True)
                print("Fila eliminada exitosamente en memoria.")
            else:
                print("Índice fuera de rango.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

    #  Mostrar resumen estadístico (conteo, mínimos, máximos, medias)
    elif option == "7":
        if data.empty:
            print("No hay datos para calcular estadísticas.")
        else:
            print("\n--- Resumen Estadístico ---")
            print(data.describe())

    # Graficar relaciones entre dos columnas numéricas
    elif option == "8":
        if data.empty:
            print("No hay datos para generar gráficos.")
            continue
        print("\nColumnas disponibles:", list(data.columns))
        column_x = input("Ingrese la columna para el eje X (ej: year): ").strip()
        column_y = input("Ingrese la columna para el eje Y (ej: total_records): ").strip()

        if column_x in data.columns and column_y in data.columns:
            try:
                plt.figure(figsize=(9, 5))
                plt.scatter(data[column_x], data[column_y], color='purple', alpha=0.6)
                plt.xlabel(column_x)
                plt.ylabel(column_y)
                plt.title(f"Gráfico de dispersión: {column_x} vs {column_y}")
                plt.grid(True, linestyle='--', alpha=0.5)
                plt.tight_layout()
                plt.show()
            except Exception as e:
                print(f"❌ No se pudo graficar. Asegúrese de elegir columnas numéricas. Error: {e}")
        else:
            print("Una o ambas columnas no existen en el archivo.")

    #  Guardar de forma física los cambios en el archivo CSV original
    elif option == "9":
        if data.empty:
            print("No hay datos para guardar.")
        else:
            try:
                # Al guardar mantenemos sep='\t' para no dañar la estructura original del archivo de GBIF
                data.to_csv(ruta_csv, sep='\t', index=False, encoding="utf-8")
                print(f"💾 ¡Cambios guardados con éxito en la ruta: {ruta_csv}")
            except Exception as e:
                print(f"No se pudieron guardar los cambios: {e}")


    elif option == "10":
        print("Saliendo del programa.")
        break

    # =====================================================================
    # NUEVA OPCIÓN: COMPARACIÓN DE BASES DE DATOS (Parte hecha con Ia)
    # =====================================================================
    elif option == "11":
        print("\n🔄 Iniciando comparación de bases de datos...")
        
        if data.empty:
            print(" No puedes comparar porque la base de datos actual está vacía.")
            continue
            
        if not os.path.exists(ruta_csv_anterior):
            print(f" No se encontró el segundo archivo para comparar en: {ruta_csv_anterior}")
            continue

        try:
            # Cargar el archivo viejo/anterior
            data_anterior = pd.read_csv(ruta_csv_anterior, sep='\t', encoding="utf-8")
            print(f" Archivo anterior cargado con {len(data_anterior)} registros.")

            # Buscar registros nuevos (llaves en el archivo actual que NO estaban en el anterior)
            nuevos = data[~data['dataset_key'].isin(data_anterior['dataset_key'])]
            
            print("-" * 50)
            print(f" RESULTADO: Se encontraron {len(nuevos)} registros nuevos en la base actual.")
            print("-" * 50)
            
            if not nuevos.empty:
                print("\nMuestra de los nuevos datasets detectados:")
                # Muestra las primeras filas de las columnas clave
                print(nuevos[['dataset_key', 'total_records', 'number_downloads']].head())
                
                # Preguntar si desea guardar el reporte de diferencias
                guardar = input("\n¿Desea guardar los registros nuevos en un archivo separado? (s/n): ").strip().lower()
                if guardar == 's':
                    ruta_reporte = r""
                    nuevos.to_csv(ruta_reporte, sep='\t', index=False, encoding="utf-8")
                    print(f" Reporte guardado con éxito en: {ruta_reporte}")
            else:
                print("ℹ No hay cambios. Ambas bases de datos tienen los mismos identificadores.")

        except Exception as e:
            print(f" Error durante la comparación: {e}")

    else:
        print("Opción no válida.")






