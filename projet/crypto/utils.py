import ccxt

def initialize_exchange(exchange_name, api_key, secret, password=None):
    try:
        # Création de l'instance de l'exchange
        exchange_class = getattr(ccxt, exchange_name)
        exchange_params = {
            'apiKey': api_key,
            'secret': secret,
            'enableRateLimit': True,
        }
        
        # Si l'exchange est Kucoin, ajouter le mot de passe
        if exchange_name == 'kucoin':
            exchange_params['password'] = password
        
        # Initialisation de l'exchange
        exchange = exchange_class(exchange_params)
        
        # Vérification des informations d'authentification en accédant au solde
        exchange.fetch_balance()
        return True
    
    except ccxt.AuthenticationError:
        return f"Échec de l'authentification pour {exchange_name.capitalize()}. Vérifiez vos clés API."
    
    except ccxt.BaseError as e:
        return f"Une erreur s'est produite avec {exchange_name.capitalize()} : {str(e)}"
