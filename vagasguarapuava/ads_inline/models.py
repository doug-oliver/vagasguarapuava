from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class InlineAd(models.Model):
    title = models.CharField("Título do Anúncio", max_length=150)

    image_desktop = models.ImageField(
        "Imagem Desktop (1200x300)",
        upload_to="ads_inline/desktop/",
        help_text="Tamanho recomendado: 1200 x 300px",  # RUF001 já corrigido
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    image_mobile = models.ImageField(
        "Imagem Mobile (768x250)",
        upload_to="ads_inline/mobile/",
        help_text="Tamanho recomendado: 768 x 250px",  # RUF001 já corrigido
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )

    # DJ001 corrigido: URLField não aceita null=True
    url = models.URLField(
        "Link do anúncio",
        blank=True,
        default="",
    )
    target = models.CharField(
        max_length=10,
        choices=[("_self", "Mesma aba"), ("_blank", "Nova aba")],
        default="_blank",
        verbose_name="Abrir link em",
    )

    start_date = models.DateField("Início", default=timezone.now)
    end_date = models.DateField("Fim", null=True, blank=True)
    is_active = models.BooleanField("Ativo", default=True)

    impressions = models.PositiveIntegerField(default=0, editable=False)
    clicks = models.PositiveIntegerField(default=0, editable=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Anúncio Inline (entre vagas)"
        verbose_name_plural = "Anúncios Inline (entre vagas)"
        ordering = ["-is_active", "start_date"]

    def __str__(self) -> str:
        return self.title

    def is_current(self) -> bool:
        today = timezone.now().date()
        if not self.is_active:
            return False
        if self.start_date > today:
            return False
        return not (self.end_date and self.end_date < today)

    def increment_impressions(self) -> None:
        self.impressions += 1
        self.save(update_fields=["impressions"])

    def increment_clicks(self) -> None:
        self.clicks += 1
        self.save(update_fields=["clicks"])
