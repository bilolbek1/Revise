from django.db import models
from django.contrib.auth import get_user_model



User = get_user_model()



STATUS_CHOICES = [
    ('active', 'ACTIVE'),
    ('done', 'DONE')
]




class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    message = models.TextField()
    status = models.CharField(max_length=10, default='active', choices=STATUS_CHOICES)
    start_time = models.DateField()

    def __str__(self):
        return f"{self.title}".upper()
