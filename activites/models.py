from django.db import models

# Create your models here.
from django.db import models

class Responsable(models.Model):
    SPECIALITE_CHOICES = [
        ('BAFA', 'BAFA'),
        ('Sport', 'Sport'),
        ('Secourisme', 'Secourisme'),
        ('Artistique', 'Artistique'),
        ('Nature', 'Nature'),
        ('Autre', 'Autre'),
    ]
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=50, choices=SPECIALITE_CHOICES)

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.specialite})"

    class Meta:
        verbose_name = "Responsable"
        ordering = ['nom']


class Materiel(models.Model):
    ETAT_CHOICES = [
        ('bon', 'Bon état'),
        ('moyen', 'État moyen'),
        ('mauvais', 'Mauvais état'),
    ]
    nom_article = models.CharField(max_length=200)
    quantite_disponible = models.PositiveIntegerField(default=0)
    etat = models.CharField(max_length=20, choices=ETAT_CHOICES, default='bon')

    def __str__(self):
        return f"{self.nom_article} (x{self.quantite_disponible})"

    class Meta:
        verbose_name = "Matériel"
        ordering = ['nom_article']


class Activite(models.Model):
    TYPE_CHOICES = [
        ('nautique', 'Nautique'),
        ('terrestre', 'Terrestre'),
        ('soiree', 'Soirée'),
        ('randonnee', 'Randonnée'),
        ('sport', 'Sport'),
        ('artistique', 'Artistique'),
        ('autre', 'Autre'),
    ]
    nom = models.CharField(max_length=200)
    type_activite = models.CharField(max_length=50, choices=TYPE_CHOICES, default='autre')
    duree = models.PositiveIntegerField(help_text="Durée en minutes")
    responsable = models.ForeignKey(Responsable, on_delete=models.SET_NULL, null=True, blank=True, related_name='activites')
    materiel_requis = models.ManyToManyField(Materiel, blank=True, related_name='activites')
    date_debut = models.DateTimeField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.nom

    @property
    def duree_heures(self):
        h = self.duree // 60
        m = self.duree % 60
        if h and m:
            return f"{h}h{m:02d}"
        elif h:
            return f"{h}h"
        return f"{m}min"

    class Meta:
        verbose_name = "Activité"
        ordering = ['date_debut']