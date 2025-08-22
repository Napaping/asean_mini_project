from django.shortcuts import render
from django.http import HttpResponse
from .models import Asean

def index(request):
    asean = Asean.objects.all()
    return render(request, 'index.html',
    {'asean':asean})

def th(request):
    return render(request, 'th.html')

def cam(request):
    return render(request, 'cambo.html')

def bru(request):
    return render(request, 'brun.html')

def indo(request):
    return render(request, 'indo.html')

def lao(request):
    return render(request, 'lao.html')

def mala(request):
    return render(request, 'malay.html')

def myan(request):
    return render(request, 'myan.html')

def phil(request):
    return render(request, 'philip.html')

def sing(request):
    return render(request, 'singa.html')

def viet(request):
    return render(request, 'vietnam.html')

