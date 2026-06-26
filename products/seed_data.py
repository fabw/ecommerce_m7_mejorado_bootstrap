from decimal import Decimal
from products.models import Categoria, Producto


Producto.objects.all().delete()
Categoria.objects.all().delete()


electronica = Categoria.objects.create(nombre="Electrónica")
hogar = Categoria.objects.create(nombre="Hogar")
accesorios = Categoria.objects.create(nombre="Accesorios")


productos = [
    {
        "nombre": "Teclado mecánico",
        "descripcion": "Teclado mecánico para escritorio.",
        "precio": Decimal("49.99"),
        "stock": 15,
        "categoria": accesorios,
        "activo": True,
    },
    {
        "nombre": "Mouse inalámbrico",
        "descripcion": "Mouse inalámbrico ergonómico.",
        "precio": Decimal("19.99"),
        "stock": 30,
        "categoria": accesorios,
        "activo": True,
    },
    {
        "nombre": "Monitor 24 pulgadas",
        "descripcion": "Monitor LED de 24 pulgadas.",
        "precio": Decimal("139.90"),
        "stock": 8,
        "categoria": electronica,
        "activo": True,
    },
    {
        "nombre": "Audífonos Bluetooth",
        "descripcion": "Audífonos inalámbricos con micrófono.",
        "precio": Decimal("34.50"),
        "stock": 20,
        "categoria": electronica,
        "activo": True,
    },
    {
        "nombre": "Base para notebook",
        "descripcion": "Soporte ajustable para notebook.",
        "precio": Decimal("24.99"),
        "stock": 12,
        "categoria": accesorios,
        "activo": True,
    },
    {
        "nombre": "Lámpara LED escritorio",
        "descripcion": "Lámpara LED para mesa de trabajo.",
        "precio": Decimal("18.75"),
        "stock": 25,
        "categoria": hogar,
        "activo": True,
    },
    {
        "nombre": "Regleta eléctrica",
        "descripcion": "Regleta eléctrica de seis tomas.",
        "precio": Decimal("12.99"),
        "stock": 40,
        "categoria": hogar,
        "activo": True,
    },
    {
        "nombre": "Cargador USB-C",
        "descripcion": "Cargador rápido USB-C.",
        "precio": Decimal("16.90"),
        "stock": 35,
        "categoria": electronica,
        "activo": True,
    },
    {
        "nombre": "Alfombrilla XL",
        "descripcion": "Alfombrilla extendida para teclado y mouse.",
        "precio": Decimal("14.50"),
        "stock": 22,
        "categoria": accesorios,
        "activo": True,
    },
    {
        "nombre": "Organizador de cables",
        "descripcion": "Kit para ordenar cables de escritorio.",
        "precio": Decimal("9.99"),
        "stock": 50,
        "categoria": hogar,
        "activo": True,
    },
]


for producto in productos:
    Producto.objects.create(**producto)