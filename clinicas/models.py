import uuid
from django.db import models


class ClinicaQuerySet(models.QuerySet):
    def ativas(self):
        return self.filter(status=True).order_by("nome")

    def buscar_publicas(self, termo=""):
        qs = self.ativas()
        if termo:
            qs = qs.filter(nome__icontains=termo.strip())
        return qs


class Clinica(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=255)
    cnpj = models.CharField(max_length=20)
    endereco = models.TextField()
    telefone = models.CharField(max_length=30, blank=True, default="")
    email = models.EmailField(max_length=255, blank=True, default="")
    horario_funcionamento = models.CharField(max_length=255, blank=True, default="")
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ClinicaQuerySet.as_manager()

    class Meta:
        db_table = "clinicas"
        ordering = ["nome"]
        verbose_name = "Clínica"
        verbose_name_plural = "Clínicas"

    def __str__(self):
        return self.nome