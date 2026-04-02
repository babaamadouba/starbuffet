from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import Traiteur
from .forms import TraiteurForm
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login

# LISTE DES TRAITEURS
def liste_traiteurs(request):
    traiteurs = Traiteur.objects.all()
    return render(request, 'liste.html', {'traiteurs': traiteurs})

# DÉTAIL D'UN TRAITEUR
def detail_traiteur(request, id):
    traiteur = get_object_or_404(Traiteur, id=id)
    return render(request, 'detail_traiteur.html', {'traiteur': traiteur})

# INSCRIPTION D'UN TRAITEUR

def inscrire_traiteur(request):
    if request.method == 'POST':
        form = TraiteurForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_traiteurs')
    else:
        form = TraiteurForm()
    return render(request, 'formulaire.html', {'form': form})

# CONNEXION
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('liste_traiteurs')
        else:
            return render(request, 'login.html', {'error': 'Identifiants incorrects'})
    return render(request, 'login.html')

# DÉCONNEXION
def logout_user(request):
    logout(request)
    return redirect('login')


def inscrire(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            error = "Les mots de passe ne correspondent pas."
            return render(request, 'inscrire.html', {'error': error})

        if User.objects.filter(username=username).exists():
            error = "Ce nom d'utilisateur existe déjà."
            return render(request, 'inscrire.html', {'error': error})

        if User.objects.filter(email=email).exists():
            error = "Cet email est déjà utilisé."
            return render(request, 'inscrire.html', {'error': error})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        login(request, user)  # Connecte l'utilisateur directement
        return redirect('home')  # Redirige vers l'accueil

    return render(request, 'inscription.html')
