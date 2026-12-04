from django.db import models


class Pacjent(models.Model):
    nazwisko = models.CharField(max_length=50)
    imie = models.CharField(max_length=50)
    miasto = models.CharField(max_length=50, default="Białystok")
    ulica = models.CharField(max_length=50)
    wiek = models.IntegerField()

    def __str__(self):
        return f"{self.imie} {self.nazwisko}"

class Wizyta(models.Model):
    data = models.DateField()
    zalecenia = models.TextField()
    pacjent = models.ForeignKey(Pacjent, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.data} {self.pacjent.nazwisko}"