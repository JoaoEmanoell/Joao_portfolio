import logging

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


def send_contact_email(contact):
    if not all([
        settings.BREVO_API_KEY,
        settings.BREVO_SENDER_EMAIL,
        settings.CONTACT_RECIPIENT_EMAIL,
    ]):
        logger.warning('Brevo não configurado.')
        return False

    url = 'https://api.brevo.com/v3/smtp/email'

    headers = {
        'api-key': settings.BREVO_API_KEY,
        'accept': 'application/json',
        'content-type': 'application/json',
    }

    payload = {
        'sender': {
            'name': settings.BREVO_SENDER_NAME,
            'email': settings.BREVO_SENDER_EMAIL,
        },
        'to': [
            {
                'email': settings.CONTACT_RECIPIENT_EMAIL,
            },
        ],
        'replyTo': {
            'email': contact.email,
        },
        'subject': 'Nova mensagem - João Dev',
        'textContent': (
            'Você recebeu uma mensagem pelo portfólio.\n\n'
            f'Nome: {contact.name}\n'
            f'E-mail: {contact.email}\n\n'
            f'Mensagem:\n{contact.message}'
        ),
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        return True

    except requests.RequestException:
        logger.warning('Falha no envio de e-mail pelo Brevo.')
        return False
