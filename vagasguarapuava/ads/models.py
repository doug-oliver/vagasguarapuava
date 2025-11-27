# vagasguarapuava/ads/models.py
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class Ad(models.Model):
    title = models.CharField("Título do Anúncio", max_length=150)

    # Imagens separadas
    image_desktop = models.ImageField(
        "Imagem Desktop (1920x500)",
        upload_to="ads/desktop/",
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    image_mobile = models.ImageField(
        "Imagem Mobile (768x300)",
        upload_to="ads/mobile/",
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )

    url = models.URLField("Link do Anúncio", blank=True)
    target = models.CharField(
        "Abrir em",
        max_length=10,
        choices=[("_self", "Mesma aba"), ("_blank", "Nova aba")],
        default="_blank",
    )

    start_date = models.DateField("Início", default=timezone.now)
    end_date = models.DateField("Fim", null=True, blank=True)
    is_active = models.BooleanField("Ativo", default=True)

    impressions = models.PositiveIntegerField(default=0, editable=False)
    clicks = models.PositiveIntegerField(default=0, editable=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = "ads"
        verbose_name = "Anúncio"
        ordering = ["-is_active", "start_date"]

    def __str__(self):
        return self.title

    def is_current(self):
        today = timezone.now().date()
        if not self.is_active:
            return False
        if self.start_date > today:
            return False
        return not (self.end_date and self.end_date < today)

    def increment_impressions(self):
        self.impressions += 1
        self.save(update_fields=["impressions"])

    def increment_clicks(self):
        self.clicks += 1
        self.save(update_fields=["clicks"])
