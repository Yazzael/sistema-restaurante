# Sistema de Gestión para el Restaurante

Sistema completo de gestión para restaurantes desarrollado con Django y MariaDB.

## Características

- **Gestión de Comandas**: Los meseros pueden crear y gestionar órdenes
- **Panel de Cocina**: Control de comandas
- **Sistema de Caja**: Procesamiento de pagos y generación de tickets
- **Control de Inventario**: Gestión de insumos y stock
- **Panel de Gerencia**: Control total del sistema y empleados

## Roles en mi sistema

- **Gerente**: Control total, gestión de empleados y menú
- **Cocina**: Ver y actualizar estado de comandas
- **Caja**: Procesar pagos y generar tickets
- **Mesero**: Crear comandas y gestionar mesas
- **Almacén**: Control de inventario

## Tecnologías usadas en mi proyecto

- Python 3.11+
- Django 5.2
- MariaDB
- HTML/CSS/JavaScript
- Bootstrap (Tailwind-inspired)

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/Yazzael/sistema-restaurante.git
cd sistema-restaurante
```

2. Crear entorno virtual:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar base de datos en `config/settings.py`

5. Ejecutar migraciones:
```bash
python manage.py migrate
```

6. Crear superusuario:
```bash
python manage.py createsuperuser
```

7. Ejecutar servidor:
```bash
python manage.py runserver
```

8. Abrir en navegador: `http://127.0.0.1:8000/`

## Screenshots

*(Aquí puedes agregar capturas de pantalla después)*

## Licencia

Proyecto académico - [Tu Nombre] - 2024

## Autor

**[Kevin Yazael Lujano Pérez]**
- GitHub: [Yazzael](https://github.com/Yazzael)