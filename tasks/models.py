from django.conf import settings
from django.db import models

class Task(models.Model):
    STATUS = (("pending","Pending"),("completed","Completed"))
    PRIORITY = ((1,"High"),(2,"Normal"),(3,"Low"))

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default="pending")
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.PositiveSmallIntegerField(choices=PRIORITY, default=2)

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return self.title
