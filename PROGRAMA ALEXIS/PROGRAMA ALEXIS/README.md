# 🚀 Sistema de Inventario y Gestión

Este es un sistema de gestión de inventario, ventas, proveedores y contabilidad, desarrollado con **Flask** para el backend y **HTML/JavaScript** para el frontend. La base de datos utilizada es **PostgreSQL**.

## ✨ Características

* **Gestión de Repuestos:** Permite registrar nuevos repuestos con su nombre, marca, cantidad y precio.
* **Registro de Ventas:** Facilita el registro de ventas, asociando un cliente con un repuesto, cantidad y precio.
* **Alertas de Stock:** Permite crear alertas para repuestos, útil para gestionar el bajo stock.
* **Gestión de Proveedores:** Funcionalidad para registrar y listar proveedores.
* **Inventario:** Módulo para revisar el stock de todos los repuestos disponibles.
* **Contabilidad:** Permite registrar transacciones, facturas y recibos, además de generar reportes y alertas de balance.

## 📋 Requisitos

Antes de comenzar, asegúrate de tener instalado lo siguiente:

* **Python 3.x**
* **pip** (el instalador de paquetes de Python)
* **PostgreSQL** (base de datos)

## ⚙️ Configuración e Instalación

1.  **Clonar el repositorio** (si aplica) o asegúrate de tener todos los archivos en un mismo directorio.

2.  **Crea el entorno virtual** (opcional, pero recomendado) y activa:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instala las dependencias de Python:**
    ```bash
    pip install Flask psycopg2-binary Flask-Cors
    ```

4.  **Configura la base de datos:**
    * Abre tu cliente de PostgreSQL (como pgAdmin).
    * Crea una base de datos con el nombre `inventario_db`.
    * Ejecuta las siguientes sentencias SQL para crear las tablas necesarias:
        ```sql
        CREATE TABLE repuestos (
            id SERIAL PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            marca VARCHAR(255),
            cantidad INTEGER NOT NULL,
            precio NUMERIC(10, 2) NOT NULL
        );

        CREATE TABLE ventas (
            id SERIAL PRIMARY KEY,
            cliente VARCHAR(255) NOT NULL,
            repuesto VARCHAR(255) NOT NULL,
            precio NUMERIC(10, 2) NOT NULL,
            cantidad INTEGER NOT NULL,
            comentario TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE alertas (
            id SERIAL PRIMARY KEY,
            repuesto VARCHAR(255) NOT NULL,
            fecha DATE NOT NULL,
            comentario TEXT,
            estado VARCHAR(50)
        );

        CREATE TABLE proveedores (
            id SERIAL PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            contacto VARCHAR(255)
        );

        CREATE TABLE contabilidad (
            id SERIAL PRIMARY KEY,
            factura INTEGER,
            recibo INTEGER,
            estado_cuenta INTEGER,
            reporte INTEGER,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        ```

5.  **Asegura la estructura del proyecto:**
    * Crea una carpeta llamada `static` en el mismo directorio que `app.py`.
    * Mueve todos los archivos HTML (`index.html`, `vendedor.html`, etc.) a esta carpeta `static`.

## 🚀 Uso

1.  **Inicia el servidor Flask:**
    ```bash
    python app.py
    ```

2.  **Accede a la aplicación:**
    * Abre tu navegador web.
    * Ve a la dirección **`http://127.0.0.1:5000`** para acceder a la página principal. Desde allí, puedes navegar a los diferentes paneles (Vendedor, Administrador, Contador).