
from django.db import models


class Probe(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class SignalAudit(models.Model):
    probe_name = models.CharField(max_length=100)
    message = models.CharField(max_length=200)

    def __str__(self):
        return self.probe_name
