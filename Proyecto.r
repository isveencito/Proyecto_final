#Libreria
#tyderverse
library(readr)
library(dplyr)
library(ggplot2)
#Archivo
data <- read_csv("Programacion/dataset.csv")
#(por si no encuentra el archivo, parte hecha con IA)
tryCatch(

  {
      datos <- read.csv("datos.csv")

    print("CSV cargado correctamente")

  },

  error = function(e) {

    print("Error al cargar CSV")

  }
)
#menu
repeat {

  cat("\n========== MENU ==========\n")
  cat("1. Mostrar datos\n")
  cat("2. Mostrar columnas\n")
  cat("3. Buscar dato\n")
  cat("4. Agregar dato\n")
  cat("5. Editar dato\n")
  cat("6. Eliminar dato\n")
  cat("7. Estadísticas\n")
  cat("8. Graficar\n")
  cat("9. Guardar cambios\n")
  cat("10. Salir\n")
 opcion <- readline("\nSeleccione una opción: ")
}
#opciones
#mostrar datos
if(opcion == "1") {

  mostrar_datos(datos)

}
#mostrar columnas
else if(opcion == "2") {

  buscar_datos(datos)

}
#buscar dato
else if(opcion == "3") {

  datos <- eliminar_datos(datos)

}
#agregar dato
else if(opcion =="4") {

  datos <- agregar_datos(datos)
}
#editar dato (hecho con IA)
else if(opcion == "5") {

  datos <- editar_datos(datos)
}
#eliminar dato
else if(opcion == "6") {

  datos <- eliminar_datos(datos)

}
#estadisticas
else if(opcion == "7") {

  mostrar_estadisticas(datos)

}
#graficar
else if(opcion == "8") {

  graficar_datos(datos)

}
#guardar cambios
else if(opcion == "9") {

  guardar_cambios(datos)

}
#salir
else if(opcion == "10") {

  cat("Saliendo del programa...\n")
  break

}

else {

  cat("Opción no válida. Intente nuevamente.\n")

}
