
import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Probe, SignalAudit


@receiver(post_save, sender=Probe)
def my_receiver(sender, instance, using, **kwargs):

    print("Signal started")

    print("Receiver Thread ID:", threading.get_ident())

    time.sleep(2)

    SignalAudit.objects.using(using).create(
        probe_name=instance.name,
        message="Signal executed"
    )

    print("Signal finished")
