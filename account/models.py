from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save
# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    reset_password_token = models.CharField(max_length=50, blank=True, null=True,default="")
    reset_password_expires = models.DateTimeField(blank=True, null=True)


@receiver(post_save, sender=User)
def save_profile(sender, instance, created, **kwargs):
    print("instance:", instance)
    user = instance
    if created:
       profile = Profile(user=user)
       profile.save()
