from django.shortcuts import render, redirect
from django.views.generic import DetailView, ListView, CreateView, UpdateView
from django.urls import reverse_lazy
from crypto.forms import *
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from crypto.form import *
from django.views.generic import *
from .utils import initialize_exchange 
from django.http import JsonResponse
import requests
from datetime import datetime
from decimal import Decimal
import time


# Create your views here.
def index(request):
    return render(request, "crypto/index.html")

@login_required
def appli(request):
    return render(request, 'crypto/appli.html')


def signup_view(request):
    if request.method == 'POST':
        form =  SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            print(f"User created: {user.username}, Email: {user.email}")
            login(request, user)
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'crypto/signup.html', {'form': form})

class ProfilDetailView(DetailView):
    model = Compte
    template_name = 'crypto/profil.html'
    context_object_name = 'compte'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        compte = self.get_object()

        plateformes = [
            {'nom': 'Kucoin', 'logo': 'css/kcs.png', 'url': 'https://kucoin'},
            {'nom': 'Gateio', 'logo': 'css/gateio-logo.png', 'url': 'https://gate.io'},
            {'nom': 'Okx', 'logo': 'css/okx_icon.png', 'url': 'https://okx.com'},
            {'nom': 'Binance', 'logo': 'css/binance_icon.png', 'url': 'https://binance.com'},
        ]

        # Vérifier si chaque plateforme est active pour ce compte
        for plateforme in plateformes:
            plateforme['actif'] = compte.plateforme.filter(nom=plateforme['nom']).exists()

        context['plateformes'] = plateformes
        return context

class UserUpdateView(UpdateView):
    model = User
    form_class = CustomUserUpdateForm
    template_name = 'crypto/update_profil.html'
    success_url = reverse_lazy('appli')
    context_object_name = 'objet' 
    
class PlateformeListView(ListView):
    model = Compte
    template_name = 'crypto/profil_compte.html'
    context_object_name = 'plateformes'
    
    def get_queryset(self):
        # Filtre les comptes associés à l'utilisateur connecté
        comptes = Compte.objects.filter(proprietaire=self.request.user)
        # Récupère toutes les plateformes associées à ces comptes
        plateformes = Plateforme.objects.filter(compte__in=comptes).distinct()
        return plateformes
    
class PlateformeCreateView(LoginRequiredMixin, CreateView):
    model = Plateforme
    form_class = CreatePlateforme
    template_name = 'crypto/create_plateforme.html'
    success_url = reverse_lazy('appli') 

    def form_valid(self, form):
        # Récupérer le compte de l'utilisateur connecté
        compte = Compte.objects.get(proprietaire=self.request.user)
        form.instance.compte = compte
        
        # Extraire les données du formulaire
        exchange_name = form.cleaned_data['nom'].lower()
        api_key = form.cleaned_data['apiKey']
        secret = form.cleaned_data['secret']
        password = form.cleaned_data['password']

        # Vérifier les informations d'authentification
        verification_result = initialize_exchange(exchange_name, api_key, secret, password)

        if verification_result is True:
            # Authentification réussie, procéder à l'enregistrement
            return super().form_valid(form)
        else:
            # Authentification échouée, afficher un message d'erreur
            form.add_error(None, verification_result)
            return self.form_invalid(form)
        
class PlateformeUpdateView(UpdateView):
    model = Plateforme
    form_class = PlateformeForm
    template_name = 'crypto/update_plateforme.html'
    success_url = reverse_lazy('compte')
    
def get_gateio_price(monnaie):
    base_url = 'https://api.gate.io/api2/1/ticker/'
    url = f"{base_url}{monnaie}_usdt"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data['last']
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return price, current_time
    else:
        return None, None

def get_kucoin_price(currency):
    currency = currency.upper()
    base_url = 'https://api.kucoin.com/api/v1/market/orderbook/level1'
    url = f"{base_url}?symbol={currency}-USDT"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data['data']['price']
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return price, current_time
    else:
        print(f"Impossible de récupérer le prix de {currency.upper()} sur KuCoin. Erreur : {response.status_code}")


def get_binance_price(symbol):
    url = f'https://api.binance.com/api/v3/ticker/price?symbol={symbol.upper()}USDT'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data['price']
        timestamp = datetime.now().strftime('%H:%M:%S %d-%m-%Y')
        return price, timestamp
    else:
        raise Exception(f"Erreur lors de la récupération des données : {response.status_code}")


def afficher_prix(request):
    symbol = request.GET.get('symbol', 'BTC').upper()
    dict_prix = {}
    dict = {
        "gateio": get_gateio_price,
        "binance": get_binance_price,
        "kucoin": get_kucoin_price
        # Ajoutez les autres plateformes ici...
    }

    try:
        for cle, valeur in dict.items():
            prix, temps = valeur(symbol)
            if prix:
                dict_prix[cle] = float(prix)

        if dict_prix:
            valeur_min = min(dict_prix.values())
            valeur_max = max(dict_prix.values())
            cle_min = min(dict_prix, key=dict_prix.get)
            cle_max = max(dict_prix, key=dict_prix.get)
            difference = float(valeur_max) - float(valeur_min)
            percent = (difference / float(valeur_min)) * 100

            context = {
                'symbol': symbol,
                'dict_prix': dict_prix,
                'valeur_min': valeur_min,
                'valeur_max': valeur_max,
                'cle_min': cle_min,
                'cle_max': cle_max,
                'difference': difference,
                'percent': round(Decimal(percent), 2)
            }
            return render(request, 'crypto/prix.html', context)
        else:
            return JsonResponse({'error': 'Aucun prix trouvé pour ce symbole.'})
    except Exception as e:
        return JsonResponse({'error': str(e)})