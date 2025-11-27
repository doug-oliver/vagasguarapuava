# jobs/admin.py
from django.contrib import admin

from .models import Job
from .models import JobViewLog


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "job_type",
        "is_active",
        "created_at",
        "views_count",
    )
    list_filter = ("is_active", "job_type", "created_at")
    search_fields = ("title", "company__username", "company__email", "description")
    readonly_fields = ("views_count", "created_at")
    ordering = ("-created_at",)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("company")


@admin.register(JobViewLog)
class JobViewLogAdmin(admin.ModelAdmin):
    list_display = ("job", "viewed_at", "ip_address")
    readonly_fields = ("job", "viewed_at", "ip_address")
    ordering = ("-viewed_at",)
