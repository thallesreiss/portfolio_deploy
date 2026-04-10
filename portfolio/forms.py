from django import forms
from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.widgets import ReCaptchaV2Checkbox

class ContatoForm(forms.Form):
    nome = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'contact-form__input',
            'placeholder': 'Seu nome completo',
            'required': True
        })
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'contact-form__input',
            'placeholder': 'seu@email.com',
            'required': True
        })
    )
    
    assunto = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'contact-form__input',
            'placeholder': 'Assunto da mensagem',
            'required': True
        })
    )
    
    mensagem = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'contact-form__textarea',
            'placeholder': 'Sua mensagem...',
            'rows': 5,
            'required': True
        })
    )

    captcha = ReCaptchaField(
        widget=ReCaptchaV2Checkbox(
            attrs={
                'data-theme': 'dark',  # ou 'light'
                'data-size': 'normal',  # ou 'compact'
            }
        ),
        label="Verificação de segurança"
    )
    