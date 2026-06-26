# E-commerce M7 - Proyecto final con Django

## Descripción

Este proyecto corresponde a la entrega final del módulo de e-commerce desarrollado con Django.
La aplicación implementa un flujo básico de tienda en línea con autenticación de usuarios, roles, catálogo de productos, administración de productos, carrito de compras, confirmación de compra y registro de órdenes en base de datos.

El proyecto utiliza el ORM de Django para gestionar la persistencia de datos y SQLite como motor de base de datos local.

## Repositorio público

Repositorio del proyecto:

```text
https://github.com/fabw/ecommerce_m7.git
```

## Tecnologías utilizadas

* Python
* Django
* SQLite
* HTML
* CSS
* Bootstrap 5
* Django ORM
* Sistema de autenticación de Django

## Funcionalidades principales

### Autenticación y roles

El sistema incluye dos tipos de usuario:

* **Administrador**

  * Puede iniciar sesión.
  * Puede acceder al panel de administración de productos.
  * Puede crear, editar y eliminar productos.
  * Puede revisar órdenes registradas desde el panel admin de Django.

* **Cliente**

  * Puede iniciar sesión.
  * Puede ver el catálogo de productos.
  * Puede agregar productos al carrito.
  * Puede actualizar cantidades.
  * Puede quitar productos del carrito.
  * Puede confirmar una compra.
  * La orden queda asociada a su usuario.

## Credenciales de prueba

### Usuario administrador

```text
Usuario: admin@demo.com
Contraseña: Admin12345*
```

### Usuario cliente

```text
Usuario: cliente@demo.com
Contraseña: Cliente12345*
```

## Modelos principales

La aplicación principal se llama `products`.

### Categoria

Modelo utilizado para clasificar productos.

Campos principales:

* `nombre`

### Producto

Modelo utilizado para registrar los productos del catálogo.

Campos principales:

* `nombre`
* `descripcion`
* `precio`
* `stock`
* `categoria`
* `activo`
* `creado`
* `actualizado`

### Orden

Modelo utilizado para registrar una compra confirmada.

Campos principales:

* `usuario`
* `fecha_creacion`
* `total`
* `estado`

### ItemOrden

Modelo utilizado para guardar cada producto incluido dentro de una orden.

Campos principales:

* `orden`
* `producto`
* `cantidad`
* `precio_unitario`

## Rutas principales

### Autenticación

```text
/login/
```

Pantalla de inicio de sesión.

```text
/logout/
```

Cierre de sesión.

### Catálogo y productos

```text
/products/
```

Listado de productos.
El administrador ve opciones de creación, edición y eliminación.
El cliente ve opciones para agregar productos al carrito.

```text
/products/create/
```

Creación de productos.
Solo disponible para administrador.

```text
/products/edit/<id>/
```

Edición de productos.
Solo disponible para administrador.

```text
/products/delete/<id>/
```

Eliminación de productos.
Solo disponible para administrador.

### Carrito y compra

```text
/products/cart/
```

Vista del carrito de compras.

```text
/products/cart/add/<id>/
```

Agregar producto al carrito.

```text
/products/cart/update/<id>/
```

Actualizar cantidad de un producto en el carrito.

```text
/products/cart/remove/<id>/
```

Quitar producto del carrito.

```text
/products/checkout/
```

Confirmación de compra.

```text
/products/order/success/<id>/
```

Resumen de orden confirmada.

### Panel administrativo de Django

```text
/admin/
```

Desde el panel admin se pueden revisar:

* Usuarios
* Categorías
* Productos
* Órdenes
* Ítems de orden

## Flujo principal del sistema

El flujo principal implementado es:

```text
Login → Catálogo → Agregar productos → Ver carrito → Confirmar compra → Orden registrada
```

Durante la confirmación de compra:

* Se registra una orden en la base de datos.
* La orden queda asociada al usuario autenticado.
* Se guardan los productos comprados como ítems de la orden.
* Se calcula el total de la compra.
* Se descuenta el stock de los productos comprados.
* El carrito se vacía después de confirmar la compra.

## Instalación y ejecución local

### 1. Clonar o descargar el proyecto

Ubicarse en la carpeta donde se quiera trabajar y clonar el repositorio:

```powershell
git clone https://github.com/fabw/ecommerce_m7.git
```

Entrar en la carpeta del proyecto:

```powershell
cd ecommerce_m7
```

Si se entrega como archivo `.zip`, descomprimir el proyecto y abrir la carpeta en Visual Studio Code.

### 2. Crear entorno virtual

```powershell
python -m venv venv
```

### 3. Permitir activación del entorno virtual en PowerShell

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 4. Activar entorno virtual

```powershell
.\venv\Scripts\activate
```

Debe aparecer `(venv)` al inicio de la terminal.

### 5. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 6. Aplicar migraciones

```powershell
python manage.py migrate
```

### 7. Cargar datos iniciales del catálogo

```powershell
python manage.py shell -c "exec(open('products/seed_data.py', encoding='utf-8').read())"
```

### 8. Crear usuarios de prueba

Si la base de datos entregada no incluye los usuarios de prueba, ejecutar:

```powershell
python manage.py shell -c "from django.contrib.auth.models import User; admin, _ = User.objects.get_or_create(username='admin@demo.com'); admin.email='admin@demo.com'; admin.is_staff=True; admin.is_superuser=True; admin.set_password('Admin12345*'); admin.save(); cliente, _ = User.objects.get_or_create(username='cliente@demo.com'); cliente.email='cliente@demo.com'; cliente.is_staff=False; cliente.is_superuser=False; cliente.set_password('Cliente12345*'); cliente.save(); print('Usuarios de prueba creados correctamente')"
```

### 9. Revisar configuración del proyecto

```powershell
python manage.py check
```

Resultado esperado:

```text
System check identified no issues (0 silenced).
```

### 10. Ejecutar servidor local

```powershell
python manage.py runserver
```

Abrir en el navegador:

```text
http://127.0.0.1:8000/
```

## Pruebas sugeridas

### Prueba como administrador

1. Iniciar sesión con `admin@demo.com`.
2. Revisar el catálogo.
3. Crear un producto.
4. Editar un producto.
5. Eliminar un producto.
6. Entrar al panel `/admin/`.
7. Revisar productos y órdenes.

### Prueba como cliente

1. Iniciar sesión con `cliente@demo.com`.
2. Revisar el catálogo.
3. Agregar productos al carrito.
4. Entrar a `Ver carrito`.
5. Actualizar cantidades.
6. Quitar algún producto.
7. Confirmar compra.
8. Revisar el resumen de la orden.

## Validaciones implementadas

El proyecto incluye validaciones básicas:

* Precio mayor a 0.
* Cantidad del carrito mayor a 0.
* Control de stock disponible.
* Bloqueo de creación, edición y eliminación de productos para usuarios no administradores.
* Acceso al catálogo solo para usuarios autenticados.
* Acceso a órdenes limitado al cliente dueño de la orden, salvo administrador.

## Mensajes del sistema

Se utilizan mensajes de Django para informar acciones como:

* Producto creado correctamente.
* Producto actualizado correctamente.
* Producto eliminado correctamente.
* Producto agregado al carrito.
* Cantidad actualizada.
* Producto eliminado del carrito.
* Compra confirmada.
* Errores por carrito vacío o stock insuficiente.

## Mejoras de interfaz y usabilidad

Se incorporaron mejoras visuales y de navegación:

* Integración de Bootstrap 5 mediante CDN.
* Hoja de estilos propia en `products/static/products/css/styles.css`.
* Barra de navegación con usuario autenticado y cierre de sesión.
* Pantalla de login personalizada.
* Catálogo con tabla responsive.
* Badges para estado y stock.
* Filtros por búsqueda, categoría y estado.
* Vista de carrito.
* Vista de confirmación de compra.
* Vista de orden confirmada.
* Diferenciación visual entre panel de administración y catálogo para clientes.

## Archivos principales

```text
manage.py
requirements.txt
README.md
db.sqlite3
ecommerce_project/settings.py
ecommerce_project/urls.py
products/models.py
products/forms.py
products/views.py
products/urls.py
products/admin.py
products/seed_data.py
products/templates/registration/login.html
products/templates/products/base.html
products/templates/products/product_list.html
products/templates/products/product_form.html
products/templates/products/product_confirm_delete.html
products/templates/products/cart_detail.html
products/templates/products/checkout_confirm.html
products/templates/products/order_success.html
products/static/products/css/styles.css
```

## Evidencias sugeridas para el portafolio

Se recomienda incluir capturas de:

* Pantalla de login.
* Catálogo como administrador.
* Catálogo como cliente.
* Formulario de creación o edición de producto.
* Carrito con productos agregados.
* Confirmación de compra.
* Orden registrada.
* Panel admin mostrando órdenes.
* Detalle de orden con productos comprados.
* Resultado de `python manage.py check`.

## Estado final del proyecto

El proyecto queda preparado como versión final para portafolio profesional, integrando autenticación, roles, catálogo persistente, administración de productos, carrito funcional, confirmación de compra, registro de órdenes y documentación básica para ejecución local.
