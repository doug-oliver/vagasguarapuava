# vagasguarapuava/ads/views.py
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

# --- VIEWS PÚBLICAS (APENAS LEITURA) ---
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.generic import View

from .forms import AdForm
from .models import Ad


@staff_member_required
def ad_create_view(request):
    if request.method == "POST":
        form = AdForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Anúncio criado com sucesso!")
            return redirect("ads:ad_list")
    else:
        form = AdForm()
    return render(request, "ads/ad_form.html", {"form": form, "title": "Criar Anúncio"})


@staff_member_required
def ad_list_view(request):
    ads = Ad.objects.all().order_by("-is_active", "start_date")
    return render(request, "ads/ad_list.html", {"ads": ads})


@staff_member_required
def ad_edit_view(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    if request.method == "POST":
        form = AdForm(request.POST, request.FILES, instance=ad)
        if form.is_valid():
            form.save()
            messages.success(request, "Anúncio atualizado!")
            return redirect("ads:ad_list")
    else:
        form = AdForm(instance=ad)
    return render(
        request,
        "ads/ad_form.html",
        {"form": form, "title": "Editar Anúncio", "ad": ad},
    )


@staff_member_required
@require_http_methods(["POST"])
def ad_delete_view(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    ad.delete()
    messages.success(request, "Anúncio removido.")
    return redirect("ads:ad_list")


class AdImpressionView(View):
    def get(self, request, pk):
        try:
            ad = Ad.objects.get(pk=pk, is_active=True)
            if ad.is_current():
                ad.increment_impressions()
        except Ad.DoesNotExist:
            pass
        return HttpResponse(status=204)


class AdClickView(View):
    def get(self, request, pk):
        try:
            ad = Ad.objects.get(pk=pk, is_active=True)
            if ad.is_current():
                ad.increment_clicks()
                if ad.url:
                    return redirect(ad.url)
        except Ad.DoesNotExist:
            pass
        return redirect("/")
