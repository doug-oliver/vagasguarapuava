# jobs/models.py
from django.conf import settings
from django.db import models


class Job(models.Model):
    JOB_TYPES = [
        ("full_time", "Tempo Integral"),
        ("part_time", "Meio Período"),
        ("remote", "Remoto"),
        ("hybrid", "Híbrido"),
        ("internship", "Estágio"),
        ("freelance", "Freelance"),
    ]

    title = models.CharField("Título da Vaga", max_length=200)
    description = models.TextField("Descrição")
    email_contact = models.EmailField("Email para Currículos")
    company = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jobs",
        verbose_name="Empresa",
    )
    job_type = models.CharField(  # ← NOVO CAMPO
        "Tipo de Vaga",
        max_length=20,
        choices=JOB_TYPES,
        default="full_time",
    )
    city = models.CharField("Cidade da Vaga", max_length=100, blank=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField("Ativa", default=True)
    views_count = models.PositiveIntegerField(
        "Visualizações",
        default=0,
        editable=False,
    )
    applications_count = models.PositiveIntegerField("Candidaturas", default=0)
    last_viewed_at = models.DateTimeField(null=True, blank=True, editable=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Vaga"
        verbose_name_plural = "Vagas"

    def __str__(self):
        return self.title


class JobViewLog(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="view_logs")
    viewed_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ["-viewed_at"]
        verbose_name = "Visualização"
        verbose_name_plural = "Visualizações"

    def __str__(self):
        return f"{self.job.title} - {self.viewed_at.date()}"
