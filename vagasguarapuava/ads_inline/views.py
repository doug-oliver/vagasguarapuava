# vagasguarapuava/ads_inline/views.py
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.generic import View

from .forms import InlineAdForm
from .models import InlineAd


# ==================== VIEWS ADMIN (só staff) ====================
@staff_member_required
def ad_list_view(request):
    ads = InlineAd.objects.all().order_by("-is_active", "start_date")
    return render(request, "ads_inline/ad_list.html", {"ads": ads})


@staff_member_required
def ad_create_view(request):
    if request.method == "POST":
        form = InlineAdForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Anúncio inline criado com sucesso!")
            return redirect("ads_inline:ad_list")
    else:
        form = InlineAdForm()
    return render(
        request,
        "ads_inline/ad_form.html",
        {"form": form, "title": "Criar Anúncio Inline"},
    )


@staff_member_required
def ad_edit_view(request, pk):
    ad = get_object_or_404(InlineAd, pk=pk)
    if request.method == "POST":
        form = InlineAdForm(request.POST, request.FILES, instance=ad)
        if form.is_valid():
            form.save()
            messages.success(request, "Anúncio atualizado com sucesso!")
            return redirect("ads_inline:ad_list")
    else:
        form = InlineAdForm(instance=ad)
    return render(
        request,
        "ads_inline/ad_form.html",
        {"form": form, "title": "Editar Anúncio Inline"},
    )


@staff_member_required
@require_http_methods(["POST"])
def ad_delete_view(request, pk):
    ad = get_object_or_404(InlineAd, pk=pk)
    ad.delete()
    messages.success(request, "Anúncio inline removido.")
    return redirect("ads_inline:ad_list")


# ==================== VIEWS PÚBLICAS (impressão e clique) ====================
class InlineAdImpressionView(View):
    def get(self, request, pk):
        try:
            ad = InlineAd.objects.get(pk=pk, is_active=True)
            if ad.is_current():
                ad.increment_impressions()
        except InlineAd.DoesNotExist:
            pass
        return HttpResponse(status=204)


class InlineAdClickView(View):
    def get(self, request, pk):
        try:
            ad = InlineAd.objects.get(pk=pk, is_active=True)
            if ad.is_current():
                ad.increment_clicks()
                if ad.url:
                    return redirect(ad.url)
        except InlineAd.DoesNotExist:
            pass
        return redirect("/")
