from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Clinica


def clinicas_view(request):
    termo = request.GET.get("q", "").strip()
    apenas_ativas = request.GET.get("ativas") == "1"

    if request.method == "POST":
        acao = request.POST.get("acao", "criar")

        if acao == "criar":
            nome = request.POST.get("nome", "").strip()
            cnpj = request.POST.get("cnpj", "").strip()
            endereco = request.POST.get("endereco", "").strip()
            telefone = request.POST.get("telefone", "").strip()
            email = request.POST.get("email", "").strip()
            horario_funcionamento = request.POST.get("horario_funcionamento", "").strip()
            status = request.POST.get("status") == "on"

            if not nome or not cnpj or not endereco:
                messages.error(request, "Preencha os campos obrigatórios: Nome, CNPJ e Endereço.")
                return redirect("clinicas:lista")

            Clinica.objects.create(
                nome=nome,
                cnpj=cnpj,
                endereco=endereco,
                telefone=telefone,
                email=email,
                horario_funcionamento=horario_funcionamento,
                status=status,
            )
            messages.success(request, f"Clínica '{nome}' cadastrada com sucesso!")
            return redirect("clinicas:lista")

        elif acao == "toggle_status":
            clinica = get_object_or_404(Clinica, pk=request.POST.get("clinica_id"))
            clinica.status = not clinica.status
            clinica.save(update_fields=["status", "updated_at"])
            messages.info(request, f"Status de '{clinica.nome}' atualizado.")
            return redirect("clinicas:lista")

        elif acao == "excluir":
            clinica = get_object_or_404(Clinica, pk=request.POST.get("clinica_id"))
            nome = clinica.nome
            clinica.delete()
            messages.warning(request, f"Clínica '{nome}' excluída.")
            return redirect("clinicas:lista")

    if apenas_ativas or termo:
        clinicas = Clinica.objects.buscar_publicas(termo)
    else:
        clinicas = Clinica.objects.all()

    contexto = {
        "clinicas": clinicas,
        "termo": termo,
        "apenas_ativas": apenas_ativas,
        "total_clinicas": Clinica.objects.count(),
        "total_ativas": Clinica.objects.ativas().count(),
    }
    return render(request, "clinicas/lista.html", contexto)