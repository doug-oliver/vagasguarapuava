# vagasguarapuava/ads/admin.py
from django.contrib import admin
from django.utils.html import format_html

from .models import Ad


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "current_status", "impressions", "clicks")
    list_filter = ("is_active", "start_date", "end_date")
    search_fields = ("title",)
    readonly_fields = (
        "impressions",
        "clicks",
        "created_at",
        "updated_at",
        "preview_desktop",
        "preview_mobile",
    )

    fieldsets = (
        ("Informações", {"fields": ("title", "url", "target")}),
        (
            "Imagens",
            {
                "fields": (
                    "preview_desktop",
                    "image_desktop",
                    "preview_mobile",
                    "image_mobile",
                ),
            },
        ),
        ("Período", {"fields": ("start_date", "end_date", "is_active")}),
        (
            "Estatísticas",
            {
                "fields": ("impressions", "clicks", "created_at", "updated_at"),
                "classes": ("collapse",),
            },
        ),
    )

    @admin.display(
        description="Vigente",
        boolean=True,
    )
    def current_status(self, obj):
        return obj.is_current()

    @admin.display(
        description="Prévia Desktop",
    )
    def preview_desktop(self, obj):
        if obj.image_desktop:
            return format_html(
                '<img src="{}" style="max-height: 100px; border-radius: 4px;">',
                obj.image_desktop.url,
            )
        return "Sem imagem"

    @admin.display(
        description="Prévia Mobile",
    )
    def preview_mobile(self, obj):
        if obj.image_mobile:
            return format_html(
                '<img src="{}" style="max-height: 60px; border-radius: 4px;">',
                obj.image_mobile.url,
            )
        return "Sem imagem"
