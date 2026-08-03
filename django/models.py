from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    learning_difficulty = models.CharField(max_length=50)
    parent_name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    consent = models.BooleanField(default=False)

    def __str__(self):
        return self.first_name