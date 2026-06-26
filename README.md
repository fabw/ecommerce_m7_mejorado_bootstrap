# E-commerce M7 - Proyecto final con Django

## Descripcion

Este proyecto corresponde a la entrega final del modulo de e-commerce desarrollado con Django.

La aplicacion implementa un flujo basico de tienda en linea con autenticacion de usuarios, roles, catalogo de productos, administracion de productos, carrito de compras, confirmacion de compra y registro de ordenes en base de datos.

El proyecto utiliza el ORM de Django para gestionar la persistencia de datos y SQLite como motor de base de datos local.

## Repositorio publico

Repositorio del proyecto:

```text
https://github.com/fabw/ecommerce_m7_mejorado_bootstrap.git
```

## Tecnologias utilizadas

* Python
* Django
* SQLite
* HTML
* CSS
* Bootstrap 5
* Django ORM
* Sistema de autenticacion de Django

## Funcionalidades principales

### Autenticacion y roles

El sistema incluye dos tipos de usuario:

#### Administrador

* Puede iniciar sesion.
* Puede acceder al panel de administracion de productos.
* Puede crear, editar y eliminar productos.
* Puede revisar ordenes registradas desde el panel admin de Django.

#### Cliente

* Puede iniciar sesion.
* Puede ver el catalogo de productos.
* Puede agregar productos al carrito.
* Puede actualizar cantidades.
* Puede quitar productos del carrito.
* Puede confirmar una compra.
* La orden queda asociada a su usuario.

## Credenciales de prueba

### Usuario administrador

```text
Usuario: admin@demo.com
Contrasena: Admin12345*
```

### Usuario cliente

```text
Usuario: cliente@demo.com
Contrasena: Cliente12345*
```

## Modelos principales

La aplicacion principal se llama `products`.

### Categoria

Modelo utilizado para clasificar productos.

Campo principal:

* `nombre`

### Producto

Modelo utilizado para registrar los productos del catalogo.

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

### Autenticacion

```text
/login/
```

Pantalla de inicio de sesion.

```text
/logout/
```

Cierre de sesion.

### Catalogo y productos

```text
/products/
```

Listado de productos.
El administrador ve opciones de creacion, edicion y eliminacion.
El cliente ve opciones para agregar productos al carrito.

```text
/products/create/
```

Creacion de productos. Solo disponible para administrador.

```text
/products/edit/<id>/
```

Edicion de productos. Solo disponible para administrador.

```text
/products/delete/<id>/
```

Eliminacion de productos. Solo disponible para administrador.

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

Confirmacion de compra.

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
* Categorias
* Productos
* Ordenes
* Items de orden

## Flujo principal del sistema

El flujo principal implementado es:

```text
Login -> Catalogo -> Agregar productos -> Ver carrito -> Confirmar compra -> Orden registrada
```

Durante la confirmacion de compra:

* Se registra una orden en la base de datos.
* La orden queda asociada al usuario autenticado.
* Se guardan los productos comprados como items de la orden.
* Se calcula el total de la compra.
* Se descuenta el stock de los productos comprados.
* El carrito se vacia despues de confirmar la compra.

## Instalacion y ejecucion local

### 1. Clonar o descargar el proyecto

```powershell
git clone https://github.com/fabw/ecommerce_m7_mejorado_bootstrap.git
```

Entrar en la carpeta del proyecto:

```powershell
cd ecommerce_m7_mejorado_bootstrap
```

Si se entrega como archivo `.zip`, descomprimir el proyecto y abrir la carpeta en Visual Studio Code.

### 2. Crear entorno virtual

```powershell
python -m venv venv
```

### 3. Permitir activacion del entorno virtual en PowerShell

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

### 7. Cargar datos iniciales del catalogo

```powershell
python manage.py shell -c "exec(open('products/seed_data.py', encoding='utf-8').read())"
```

### 8. Crear usuarios de prueba

Si la base de datos no incluye los usuarios de prueba, ejecutar:

```powershell
python manage.py shell -c "from django.contrib.auth.models import User; admin, _ = User.objects.get_or_create(username='admin@demo.com'); admin.email='admin@demo.com'; admin.is_staff=True; admin.is_superuser=True; admin.set_password('Admin12345*'); admin.save(); cliente, _ = User.objects.get_or_create(username='cliente@demo.com'); cliente.email='cliente@demo.com'; cliente.is_staff=False; cliente.is_superuser=False; cliente.set_password('Cliente12345*'); cliente.save(); print('Usuarios de prueba creados correctamente')"
```

### 9. Revisar configuracion del proyecto

```powershell
python manage.py check
```

Resultado esperado:

```text
System check identified no issues (0 silenced).
```

### 10. Ejecutar pruebas

```powershell
python manage.py test
```

Resultado esperado:

```text
OK
```

### 11. Ejecutar servidor local

```powershell
python manage.py runserver
```

Abrir en el navegador:

```text
http://127.0.0.1:8000/
```

## Pruebas sugeridas

### Prueba como administrador

1. Iniciar sesion con `admin@demo.com`.
2. Revisar el catalogo.
3. Crear un producto.
4. Editar un producto.
5. Eliminar un producto.
6. Entrar al panel `/admin/`.
7. Revisar productos y ordenes.

### Prueba como cliente

1. Iniciar sesion con `cliente@demo.com`.
2. Revisar el catalogo.
3. Agregar productos al carrito.
4. Entrar a `Ver carrito`.
5. Actualizar cantidades.
6. Quitar algun producto.
7. Confirmar compra.
8. Revisar el resumen de la orden.

## Validaciones implementadas

El proyecto incluye validaciones basicas:

* Precio mayor a 0.
* Cantidad del carrito mayor a 0.
* Control de stock disponible.
* Bloqueo de creacion, edicion y eliminacion de productos para usuarios no administradores.
* Acceso al catalogo solo para usuarios autenticados.
* Acceso a ordenes limitado al cliente dueno de la orden, salvo administrador.

## Mensajes del sistema

Se utilizan mensajes de Django para informar acciones como:

* Producto creado correctamente.
* Producto actualizado correctamente.
* Producto eliminado correctamente.
* Producto agregado al carrito.
* Cantidad actualizada.
* Producto eliminado del carrito.
* Compra confirmada.
* Errores por carrito vacio o stock insuficiente.

## Mejoras de interfaz y usabilidad

Se incorporaron mejoras visuales y de navegacion:

* Integracion de Bootstrap 5 mediante CDN.
* Hoja de estilos propia en `products/static/products/css/styles.css`.
* Barra de navegacion con usuario autenticado y cierre de sesion.
* Pantalla de login personalizada.
* Catalogo con tabla responsive.
* Badges para estado y stock.
* Filtros por busqueda, categoria y estado.
* Vista de carrito.
* Vista de confirmacion de compra.
* Vista de orden confirmada.
* Diferenciacion visual entre panel de administracion y catalogo para clientes.

## Archivos principales

```text
manage.py
requirements.txt
README.md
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

## Archivos no incluidos en el repositorio

Por seguridad y limpieza, el repositorio no incluye:

```text
venv/
db.sqlite3
__pycache__/
*.pyc
.env
```

Estos archivos se excluyen mediante `.gitignore`.

## Evidencias sugeridas para el portafolio

Se recomienda incluir capturas de:

* Pantalla de login.
* Catalogo como administrador.
* Catalogo como cliente.
* Formulario de creacion o edicion de producto.
* Carrito con productos agregados.
* Confirmacion de compra.
* Orden registrada.
* Panel admin mostrando ordenes.
* Detalle de orden con productos comprados.
* Resultado de `python manage.py check`.
* Resultado de `python manage.py test`.

## Estado final del proyecto

El proyecto queda preparado como version final para portafolio profesional, integrando autenticacion, roles, catalogo persistente, administracion de productos, carrito funcional, confirmacion de compra, registro de ordenes y documentacion basica para ejecucion local.
