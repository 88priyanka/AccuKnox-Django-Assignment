

import threading

from django.core.management.base import BaseCommand
from django.db import transaction

from demo.models import Probe, SignalAudit


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        # Q1 and Q2
        print("\n--- Q1 & Q2: SYNCHRONOUS AND SAME THREAD ---")

        caller_thread = threading.get_ident()

        print("Caller Thread ID:", caller_thread)
        print("Before saving")

        Probe.objects.create(name="Normal Test")

        print("After saving")

        # Q3
        print("\n--- Q3: DATABASE TRANSACTION TEST ---")

        try:
            with transaction.atomic():

                Probe.objects.create(name="Transaction Test")

                print("Probe created inside transaction")

                audit_count = SignalAudit.objects.filter(
                    probe_name="Transaction Test"
                ).count()

                print("Audit count inside transaction:", audit_count)

                raise RuntimeError("Testing rollback")

        except RuntimeError:
            print("Transaction rolled back")

        probe_count = Probe.objects.filter(
            name="Transaction Test"
        ).count()

        audit_count = SignalAudit.objects.filter(
            probe_name="Transaction Test"
        ).count()

        print("Probe count after rollback:", probe_count)
        print("Audit count after rollback:", audit_count)
