from django.db import models
class Feedback(models.Model):
    name=models.CharField(max_length=30)
    rollno=models.IntegerField()
    email=models.EmailField()
    feedback=models.CharField(max_length=120)