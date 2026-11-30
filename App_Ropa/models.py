from django.db import models

class Producto(models.Model):
    Tipo_ropa = [
        ('camisa', 'Camisa'),
        ('pantalon', 'Pantalón'),
        ('falda', 'Falda'),
        ('vestido', 'Vestido'),
        ('chaqueta', 'Chaqueta'),
        ('abrigo', 'Abrigo'),
        ('sudadera', 'Sudadera'),
        ('pijama', 'Pijama'),
        ('traje', 'Traje'),
        ('shorts', 'Shorts'),
        ('camiseta', 'Camiseta'),
        ('blusa', 'Blusa'),
    ]
    talla_choices = [
        ('XS', 'Extra Small'),
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
        ('XXL', 'Double Extra Large'),
    ]
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=Tipo_ropa)
    talla = models.CharField(max_length=3, choices=talla_choices)
    color = models.CharField(max_length=50)
    imagen = models.URLField(max_length=200, blank=True, null=True)    
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.PositiveIntegerField()
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        ordering = ['-id']