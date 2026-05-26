from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100)
    age_group = models.CharField(max_length=50, blank=True)
    coach_name = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name
