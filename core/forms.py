from django import forms
from .models import Contact


class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        labels = {'name': 'Nome', 'email': 'E-mail', 'message': 'Mensagem'}

    def clean_website(self):
        if self.cleaned_data['website']:
            raise forms.ValidationError('Envio inválido.')
        return ''
