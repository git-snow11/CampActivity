from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Activite, Responsable, Materiel
from .forms import RechercheForm


def dashboard(request):
    activites = Activite.objects.select_related('responsable').prefetch_related('materiel_requis').order_by('date_debut')
    return render(request, 'activites/dashboard.html', {
        'prochaines': activites[:5],
        'total_activites': activites.count(),
        'total_responsables': Responsable.objects.count(),
        'total_materiels': Materiel.objects.count(),
    })


def liste_activites(request):
    form = RechercheForm(request.GET)
    activites = Activite.objects.select_related('responsable').prefetch_related('materiel_requis').order_by('date_debut')
    if form.is_valid():
        if form.cleaned_data.get('q'):
            activites = activites.filter(nom__icontains=form.cleaned_data['q'])
        if form.cleaned_data.get('responsable'):
            activites = activites.filter(responsable=form.cleaned_data['responsable'])
        if form.cleaned_data.get('date_debut'):
            activites = activites.filter(date_debut__date=form.cleaned_data['date_debut'])
        if form.cleaned_data.get('materiel'):
            activites = activites.filter(materiel_requis=form.cleaned_data['materiel'])
    return render(request, 'activites/liste_activites.html', {'activites': activites, 'form': form})


def planning(request):
    activites = Activite.objects.select_related('responsable').order_by('date_debut')
    return render(request, 'activites/planning.html', {'activites': activites})


