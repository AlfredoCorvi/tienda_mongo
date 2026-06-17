from djongo import models  # 👈 Cambiado de 'django.db' a 'djongo'

class Producto(models.Model):
    """
    Modelo que representa un producto en la tienda.
    Se almacena en la colección 'productos' de tienda_db en MongoDB.
    """
    CATEGORIAS = [
        ('electronica', '💻 Electrónica'),
        ('ropa',        '👕 Ropa'),
        ('hogar',       '🏠 Hogar'),
        ('deportes',    '⚽ Deportes'),
        ('otros',       '📦 Otros'),
    ]

    # 👈 Agregamos el ID nativo de MongoDB como llave primaria
    _id        = models.ObjectIdField(primary_key=True) 
    
    sku        = models.CharField(max_length=20, unique=True, verbose_name='SKU')
    nombre     = models.CharField(max_length=100, verbose_name='Nombre')
    categoria  = models.CharField(max_length=20, choices=CATEGORIAS, default='otros', verbose_name='Categoría')
    precio     = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Precio ($)')
    stock      = models.IntegerField(default=0, verbose_name='Stock')
    activo     = models.BooleanField(default=True, verbose_name='Activo')
    fecha_alta = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de alta')

    class Meta:
        verbose_name        = 'Producto'
        verbose_name_plural = 'Productos'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.sku} — {self.nombre}'