from django.db import models

class Flight(models.Model):
    TYPE_CHOICES = [
        ('Nacional', 'Nacional'),
        ('Internacional', 'Internacional'),
    ]


    nombre = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    precio = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f"{self.name} ({self.type})"
