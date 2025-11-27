# jobs/views.py
import json
from datetime import timedelta

from ads_inline.models import InlineAd
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import CreateView
from django.views.generic import DetailView
from django.views.generic import ListView
from django.views.generic import UpdateView

from .forms import JobForm
from .models import Job
from .models import JobViewLog


# ==================== LISTA PÚBLICA DE VAGAS ====================
class JobListView(ListView):
    model = Job
    template_name = "jobs/list.html"
    context_object_name = "jobs"
    paginate_by = 18
    ordering = ["-created_at"]

    def get_queryset(self):
        queryset = super().get_queryset()

        # Busca por palavra-chave
        q = self.request.GET.get("q")
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q)
                | Q(company__username__icontains=q)
                | Q(description__icontains=q),
            )

        # SE FOR STAFF → VÊ TUDO
        if self.request.user.is_staff:
            return queryset

        # SE FOR USUÁRIO LOGADO → VÊ SÓ AS PRÓPRIAS
        if self.request.user.is_authenticated:
            return queryset.filter(company=self.request.user)

        # SE NÃO ESTIVER LOGADO → VÊ TODAS AS VAGAS ATIVAS (público)
        return queryset.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        now = timezone.now()
        context["inline_ads"] = (
            InlineAd.objects.filter(
                is_active=True,
                start_date__lte=now,
            )
            .filter(
                Q(end_date__gte=now) | Q(end_date__isnull=True),
            )
            .order_by("?")
        )
        return context


# ==================== DETALHE DA VAGA ====================
class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/detail.html"
    context_object_name = "job"

    def get_queryset(self):
        # Visitante vê apenas vagas ativas
        if self.request.user.is_authenticated and self.request.user.is_staff:
            return Job.objects.all()
        return Job.objects.filter(is_active=True)

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()

        # Só conta visualização se NÃO for o dono da vaga
        if not request.user.is_authenticated or self.object.company != request.user:
            self.object.views_count += 1
            self.object.save(update_fields=["views_count"])

            JobViewLog.objects.create(
                job=self.object,
                ip_address=request.META.get("REMOTE_ADDR"),
            )

        return self.render_to_response(self.get_context_data())


# ==================== CRIAR VAGA ====================
class JobCreateView(LoginRequiredMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = "jobs/form.html"
    success_url = reverse_lazy("jobs:list")

    def form_valid(self, form):
        form.instance.company = self.request.user
        messages.success(self.request, "Vaga criada com sucesso!")
        return super().form_valid(form)


# ==================== EDITAR VAGA ====================
class JobUpdateView(LoginRequiredMixin, UpdateView):
    model = Job
    form_class = JobForm
    template_name = "jobs/form.html"
    success_url = reverse_lazy("jobs:list")

    def get_queryset(self):
        return Job.objects.filter(company=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, "Vaga atualizada com sucesso!")
        return super().form_valid(form)


# ==================== DASHBOARD DA EMPRESA ====================
class CompanyDashboardView(LoginRequiredMixin, ListView):
    model = Job
    template_name = "jobs/dashboard.html"
    context_object_name = "jobs"

    def get_queryset(self):
        return Job.objects.filter(company=self.request.user).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        jobs = self.get_queryset()

        context["total_active_jobs"] = jobs.filter(is_active=True).count()
        context["total_closed_jobs"] = jobs.filter(is_active=False).count()
        context["total_views"] = sum(job.views_count for job in jobs)

        # Gráfico semanal
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=6)
        chart_days = []
        chart_views = []
        current = start_date
        while current <= end_date:
            day_str = current.strftime("%a")[:3]
            chart_days.append(day_str)
            day_views = JobViewLog.objects.filter(
                job__company=self.request.user,
                viewed_at__date=current,
            ).count()
            chart_views.append(day_views)
            current += timedelta(days=1)

        context["chart_days"] = json.dumps(chart_days)
        context["chart_views"] = json.dumps(chart_views)
        context["chart_status"] = json.dumps(
            [
                jobs.filter(is_active=True).count(),
                jobs.filter(is_active=False).count(),
            ],
        )

        return context


# ==================== MODERAÇÃO (SÓ STAFF) ====================
@method_decorator(staff_member_required(login_url="login"), name="dispatch")
class JobModerationListView(ListView):
    model = Job
    template_name = "jobs/job_moderation.html"
    context_object_name = "jobs"
    paginate_by = 25
    ordering = ["-created_at"]

    def get_queryset(self):
        return Job.objects.all()


# ==================== DELETAR VAGA  ====================
@user_passes_test(lambda u: u.is_staff, login_url="login")
def job_delete_view(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == "POST":
        job_title = job.title
        job.delete()
        messages.success(request, f'Vaga "{job_title}" foi excluída permanentemente.')
        return redirect("jobs:moderation")

    # Se for GET, redireciona (segurança)
    return redirect("jobs:moderation")
