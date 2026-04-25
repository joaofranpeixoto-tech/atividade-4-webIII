from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login
from .models import Lembrete


def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'usuarios/cadastro.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'usuarios/login.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'usuarios/dashboard.html')


@login_required
def lista_lembretes(request):
    busca = request.GET.get('busca', '')

    if busca:
        lembretes = Lembrete.objects.filter(
            titulo__icontains=busca,
            usuario=request.user
        )
    else:
        lembretes = Lembrete.objects.filter(usuario=request.user)

    return render(request, 'usuarios/lista_lembretes.html', {
        'lembretes': lembretes,
        'busca': busca
    })


@login_required
def criar_lembrete(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')

        Lembrete.objects.create(
            titulo=titulo,
            descricao=descricao,
            usuario=request.user
        )
        return redirect('lista_lembretes')

    return render(request, 'usuarios/form_lembrete.html')


@login_required
def editar_lembrete(request, id):
    lembrete = get_object_or_404(
        Lembrete,
        id=id,
        usuario=request.user
    )

    if request.method == 'POST':
        lembrete.titulo = request.POST.get('titulo')
        lembrete.descricao = request.POST.get('descricao')
        lembrete.save()

        return redirect('lista_lembretes')

    return render(request, 'usuarios/form_lembrete.html', {
        'lembrete': lembrete
    })


@login_required
def apagar_lembrete(request, id):
    lembrete = get_object_or_404(
        Lembrete,
        id=id,
        usuario=request.user
    )
    lembrete.delete()

    return redirect('lista_lembretes')