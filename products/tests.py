from decimal import Decimal

from django.test import TestCase

from .forms import ProductoForm
from .models import Categoria, Producto


class ProductoModelTest(TestCase):
    def test_producto_str_devuelve_nombre(self):
        categoria = Categoria.objects.create(nombre='Accesorios')
        producto = Producto.objects.create(
            nombre='Mouse inalámbrico',
            descripcion='Mouse para escritorio',
            precio=Decimal('19.99'),
            stock=10,
            categoria=categoria,
            activo=True,
        )

        self.assertEqual(str(producto), 'Mouse inalámbrico')


class ProductoFormTest(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(nombre='Electrónica')

    def test_formulario_rechaza_precio_cero(self):
        form = ProductoForm(data={
            'nombre': 'Monitor',
            'descripcion': 'Monitor LED',
            'precio': '0',
            'stock': '5',
            'categoria': self.categoria.id,
            'activo': 'on',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('precio', form.errors)
