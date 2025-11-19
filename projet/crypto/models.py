from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

# Create your models here.
class Plateforme(models.Model):
    NOM_CHOICES = [
        ('Binance', 'Binance'),
        ('Kucoin', 'KuCoin'),
        ('Gateio', 'Gate.io'),
        ('Okx', 'OKX'),
        ('Mexc', 'MEXC'),
        # Ajoutez d'autres noms de plateformes ici
    ]
    nom = models.CharField(max_length=255, choices=NOM_CHOICES)
    apiKey = models.TextField(verbose_name="cle API", unique=True)
    secret = models.TextField(verbose_name="secret API")
    password = models.TextField(verbose_name="Password API", blank=True)
    solde = models.FloatField(default=0)
    
    def __str__(self):
        return self.nom


class Compte(models.Model):
    proprietaire = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_on = models.DateField(blank=False)
    slug = models.SlugField(unique=True, blank=True)
    description = models.CharField(max_length=255, blank=False)
    plateforme = models.ManyToManyField(Plateforme, blank=True)

    def __str__(self):
        return self.description 

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.description)
        super().save(*args, **kwargs)
