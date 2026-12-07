from django.conf import settings


def business_info(request):
    return {
        'BUSINESS_NAME': settings.BUSINESS_NAME,
        'BUSINESS_PHONE': settings.BUSINESS_PHONE,
        'BUSINESS_INSTAGRAM': settings.BUSINESS_INSTAGRAM,
        'BUSINESS_WHATSAPP_LINK': settings.BUSINESS_WHATSAPP_LINK,
    }
