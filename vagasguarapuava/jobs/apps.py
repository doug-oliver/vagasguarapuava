# vagasguarapuava/jobs/apps.py
from django.apps import AppConfig


class JobsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "vagasguarapuava.jobs"
    verbose_name = "Vagas de Emprego"
