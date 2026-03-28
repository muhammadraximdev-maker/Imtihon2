from django.db import models


class Student(models.Model):
    ism = models.CharField(max_length=100)
    yosh = models.PositiveSmallIntegerField()
    kurs = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.ism} ({self.kurs}-kurs)"


class Reja(models.Model):
    sarlavha = models.CharField(max_length=200)
    batafsil = models.TextField()
    sana = models.DateField()
    bajarildi = models.BooleanField(default=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="rejalar" )

    def __str__(self):
        return self.sarlavha