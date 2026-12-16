from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import Profile, Item
from .forms import ContactForm
from .services import send_contact_email


@require_http_methods(['GET', 'POST'])
def home(request):
    form = ContactForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        now = timezone.now().timestamp()

        if now - request.session.get('last_contact', 0) < 60:
            form.add_error(
                None,
                'Aguarde um minuto antes de enviar novamente.',
            )
        else:
            contact = form.save()
            request.session['last_contact'] = now

            send_contact_email(contact)

            messages.success(request, 'Mensagem recebida!')

            return redirect('/#contato')

    items = Item.objects.filter(visible=True)

    context = {
        'profile': Profile.objects.first(),
        'projects': items.filter(kind='project'),
        'skills': items.filter(kind='skill'),
        'certificates': items.filter(kind='certificate'),
        'experiences': items.filter(kind='experience'),
        'form': form,
    }

    return render(request, 'home.html', context)
