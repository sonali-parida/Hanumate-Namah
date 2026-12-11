
from django.shortcuts import render
from .models import Verse

def home(request):
    return render(request, 'core/home.html')


def chalisa(request):
    return render(request, 'core/chalisa.html')


def naam_jap(request):
    return render(request, 'core/naam_jap.html')


def katha(request):
    return render(request, 'core/katha.html')


def chalisa(request):

    # Fetch Doha verses from the database
    dohas = Verse.objects.filter(
        section='DOHA'
    )

    # Fetch Chaupai verses from the database
    chaupais = Verse.objects.filter(
        section='CHAUPAI'
    )

    return render(request, 'core/chalisa.html', {
        'dohas': dohas,
        'chaupais': chaupais,
    })



