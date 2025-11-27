# vagasguarapuava/ads/urls.py
from django.urls import path

from . import views

app_name = "ads"

urlpatterns = [
    # --- PÁGINAS PRIVADAS (APENAS ADMIN) ---
    path("admin/create/", views.ad_create_view, name="ad_create"),
    path("admin/", views.ad_list_view, name="ad_list"),
    path("admin/edit/<int:pk>/", views.ad_edit_view, name="ad_edit"),
    path("admin/delete/<int:pk>/", views.ad_delete_view, name="ad_delete"),
    # --- ROTAS PÚBLICAS (APENAS LEITURA) ---
    path("impression/<int:pk>/", views.AdImpressionView.as_view(), name="impression"),
    path("click/<int:pk>/", views.AdClickView.as_view(), name="click"),
]
