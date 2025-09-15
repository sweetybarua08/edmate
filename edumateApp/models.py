from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    skills_have = models.JSONField(default=list)
    skills_want = models.JSONField(default=list)
    goals = models.JSONField(default=list)
    availability = models.CharField(max_length=100)
    style = models.CharField(max_length=100)

    def __str__(self):
        return self.name
