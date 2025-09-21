from django.db import models
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver



class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



@receiver(pre_save, sender=Post)
def send_code(sender, instance, **kwargs):
    print(f"{instance.title} is gonne be created !")
    print(f"code: 1234")



@receiver(post_save, sender=Post)
def message_return(sender, instance, created, **kwargs):
    print(f"New post has been successfully created !")


