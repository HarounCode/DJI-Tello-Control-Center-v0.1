import drone
def afficher_batterie(tello):
    return tello.get_battery()
def afficher_altitude(tello):
    return tello.get_height()
def afficher_temperature(tello):
    return tello.get_temperature()
def afficher_vitesse(tello):
    return tello.get_speed()

HAUTEURMAX = 30
def afficher_hauteur_max():
    return HAUTEURMAX
def afficher_connexion(connecte):
    if connecte:
        return "Connecté"
    else:
        "Déconnecté"
    def afficher_temps_de_vole():
        return drone.tello.get_flight_time()

def afficher_wifi(tello):
    signal = tello.query_wifi_signal()

    if signal >= -60:
        return "Excellent"
    elif signal >= -70:
        return "Bon"
    elif signal >= -80:
        return "Moyen"
    else:
        return "Faible"
