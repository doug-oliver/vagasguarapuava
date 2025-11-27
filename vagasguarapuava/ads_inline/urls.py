# vagasguarapuava/ads_inline/urls.py
from django.urls import path

from . import views

app_name = "ads_inline"

urlpatterns = [
    # Páginas admin
    path("admin/create/", views.ad_create_view, name="ad_create"),
    path("admin/", views.ad_list_view, name="ad_list"),
    path("admin/edit/<int:pk>/", views.ad_edit_view, name="ad_edit"),
    path("admin/delete/<int:pk>/", views.ad_delete_view, name="ad_delete"),
    # Rotas públicas (impressão/clique)
    path(
        "impression/<int:pk>/",
        views.InlineAdImpressionView.as_view(),
        name="impression",
    ),
    path("click/<int:pk>/", views.InlineAdClickView.as_view(), name="click"),
]
