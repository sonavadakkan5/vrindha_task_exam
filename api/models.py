from django.db import models

from django.contrib.auth.models import User

# Create your models here.

class Task(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    STATUS_OPTIONS =(
        ("pending","pending"),
        ("in_progress","in_progress"),
        ("completed","completed")
    )

    status =models.CharField(max_length=200,choices=STATUS_OPTIONS,default="completed")

    PRIORITY_OPTIONS =(
        ("low","low"),
        ("medium","medium"),
        ("high","high")
    )

    priority =models.CharField(max_length=200,choices=PRIORITY_OPTIONS,default="medium")

    created_date =models.DateTimeField(auto_now_add=True)

    owner =models.ForeignKey(User,on_delete=models.CASCADE)


    def __str__(self):
        return self.title


