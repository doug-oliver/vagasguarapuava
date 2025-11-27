# jobs/urls.py
from django.urls import path

from . import views

app_name = "jobs"

urlpatterns = [
    path("", views.JobListView.as_view(), name="list"),
    path("vaga/<int:pk>/", views.JobDetailView.as_view(), name="detail"),
    path("nova/", views.JobCreateView.as_view(), name="create"),
    path("editar/<int:pk>/", views.JobUpdateView.as_view(), name="update"),
    path("minhas-vagas/", views.CompanyDashboardView.as_view(), name="dashboard"),
    path("moderacao/", views.JobModerationListView.as_view(), name="moderation"),
    path("deletar/<int:pk>/", views.job_delete_view, name="job_delete"),
]
