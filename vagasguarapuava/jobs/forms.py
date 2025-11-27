# jobs/forms.py
from django import forms

from .models import Job


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            "title",
            "job_type",
            "city",
            "description",
            "email_contact",
            "is_active",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 8}),
            "city": forms.TextInput(
                attrs={"placeholder": "Ex: Guarapuava, Curitiba, São Paulo..."},
            ),
        }
        labels = {
            "title": "Título da Vaga",
            "job_type": "Tipo de Contratação",
            "city": "Cidade da Vaga (obrigatório)",
            "description": "Descrição Completa",
            "email_contact": "E-mail para Currículos",
            "is_active": "Vaga ativa (visível no site)",
        }
