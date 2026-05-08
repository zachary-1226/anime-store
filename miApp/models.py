from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    descripcion = models.TextField(blank=True, null=True)
    imagen_static = models.CharField(max_length=100, blank=True, null=True) #Aca investigue mucho como utilizar esto, para poder manejar mejor manera la incorporación de imagénes en vez de colocar urls copiadas de google imagenes xd
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

