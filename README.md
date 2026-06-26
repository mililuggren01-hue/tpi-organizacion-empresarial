# Chatbot de Gestión de Vacaciones - TPI Organización Empresarial

## Alumna

* **Nombre:** María de los Milagros Luggren
* **Carrera:** Tecnicatura Universitaria en Programación (UTN)
* **Comisión:** 12

## Descripción del Proyecto
Este proyecto consiste en un simulador de chatbot interactivo por consola desarrollado en Python. Su objetivo es automatizar el proceso administrativo de solicitud de vacaciones de una organización, vinculando un modelo de procesos BPMN 2.0 con una persistencia de datos simulada a través de un archivo de texto.

## Requisitos del Sistema
* Tener instalado **Python 3.x**.
* El archivo de datos `empleados.txt` debe encontrarse en la misma carpeta que el script ejecutable para garantizar el correcto funcionamiento de las rutas absolutas.

## Estructura del Archivo de Datos (`empleados.txt`)
El archivo utiliza el punto y coma (`;`) como delimitador y debe respetar el siguiente formato por línea:
`legajo;nombre_empleado;dias_disponibles`

Ejemplo de contenido inicial:
101;Juan Perez;14
102;Maria Luggren;21

## Instrucciones de Ejecución
1. Descargue o clone este repositorio en su máquina local.
2. Asegúrese de que tanto el script `.py` como el archivo `empleados.txt` estén en el mismo directorio.
3. Abra una terminal o consola de comandos en dicha carpeta.
4. Ejecute el programa con el siguiente comando:
   ```bash
   python chatbot.py
