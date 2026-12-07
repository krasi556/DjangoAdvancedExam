from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .tasks import send_email
from accounts.models import Profile
from django.conf import settings

UserModel = get_user_model()


@receiver(post_save, sender=UserModel)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

        if settings.EMAIL_TASKS_ENABLED:
            send_email.delay(instance.email)

