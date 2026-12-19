from django.shortcuts import render


def about(request):
    """Страница о проекте"""
    return render(request, 'core/about.html')


def contacts(request):
    """Страница контактов"""
    return render(request, 'core/contacts.html')