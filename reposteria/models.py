from django.db import models

# Create your models here.
class Galleta(models.Model):
    TIPO_GALLETA= [
        ('Chocolate', 'chocolate'),
        ('Vainilla', 'vainilla'),
        ('Almendras', 'almendras')
    ]

    nombre= models.CharField(max_length=30, null=False, blank=False, verbose_name='nombre de galleta')
    tipo = models.CharField(max_length=9, choices=TIPO_GALLETA, default='chocolate', null=False, blank=False )
    descripcion= models.TextField(max_length=200 , null=True, blank=True)
    fecha_creacion= models.DateField(auto_now=True, verbose_name='fecha de creación')
    estado= models.BooleanField(default=True)

    def __str__(self):
        return self.nombre