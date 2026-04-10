from django.shortcuts import render, get_object_or_404, redirect  # Adicione get_object_or_404
# from .dados import habilidades, projetos
from .models import Habilidade, Projeto
from .forms import ContatoForm
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib import messages

# Create your views here.
def home(request):
    if request.method == 'POST':
        form = ContatoForm(request.POST)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            assunto = form.cleaned_data['assunto']
            mensagem = form.cleaned_data['mensagem']

            corpo_email = f'Mensagem de {nome} <{email}>:\n\n{mensagem}'

            email_obj = EmailMessage(
                subject=assunto,
                body=corpo_email,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.DEFAULT_FROM_EMAIL],
                reply_to=[email],
            )
            try:
                email_obj.send(fail_silently=False)
                messages.success(request, 'Email enviado com sucesso!')
                return redirect('home')
            except Exception as e:
                messages.error(request, f'Erro ao enviar o email: {str(e)}')
    else:
        form = ContatoForm()
    habilidades = Habilidade.objects.all()
    projetos = Projeto.objects.all().order_by('-data_criacao')[:3]
    return render(request, 'home.html', {
        'habilidades': habilidades, 
        'projetos': projetos, 
        'form': form}
    )

def lista_projetos(request):
    projetos = Projeto.objects.all().order_by('-data_criacao')
    return render(request, 'projetos.html', {'projetos': projetos})

def detalhes_projeto(request, id_projeto):
    # CORREÇÃO: Use objects.get() ou get_object_or_404
    projeto = Projeto.objects.get(id=id_projeto)  # Também funciona
    
    # OU
    # projeto = get_object_or_404(Projeto, id=id_projeto)  # RECOMENDADO
    
    return render(request, 'detalhes_projeto.html', {'projeto': projeto})