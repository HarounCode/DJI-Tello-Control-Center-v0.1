import tkinter
from tkinter import ttk
import information_tello
import drone
drone.connecter()

fenetre = tkinter.Tk()
fenetre.columnconfigure(0, weight=1)
fenetre.columnconfigure(1, weight=1)
fenetre.geometry("1200x800")
fenetre.title("🚁 Tello Control Center v0.1")
fenetre.configure(bg="#101820")
fenetre.resizable(False, False)

# ==========================
# TITRE
# ==========================

titre = tkinter.Label(
    fenetre,
    text="🚁 Tello Control Center v0.1",
    font=("Arial", 30, "bold"),
    fg="#00BFFF",
    bg="#101820"
)
titre.grid(row=0, column=0, columnspan=2, pady=20)

# ==========================
# FLUX VIDÉO
# ==========================

video = tkinter.Label(
    fenetre,
    text="📷 Flux vidéo",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="black",
    width=40,
    height=15
)
video.grid(row=1, column=0, padx=20, pady=20)

# ==========================
# INFORMATIONS DRONE
# ==========================

frame_information = tkinter.Frame(
    fenetre,
    bg="#1A2430",
    bd=2,
    relief="groove"
)

frame_information.grid(
    row=1,
    column=1,
    padx=20,
    pady=20,
)

information_titre = tkinter.Label(
    frame_information,
    text="📊 Informations drone",
    font=("Arial", 22, "bold"),
    fg="#00BFFF",
    bg="#1A2430"
)
information_titre.grid(
    row=0,
    column=0,
    sticky="w",
    padx=15,
    pady=(15, 25)
)
batterie = tkinter.Label(
    frame_information,
    text="🔋 Batterie : 100%",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
batterie.grid(row=1, column=0, sticky="ew", padx=15, pady=8)

wifi = tkinter.Label(
    frame_information,
    text="📶 Wi-Fi : Excellent",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w")     # texte collé à gauche
wifi.grid(row=2, column=0, sticky="ew", padx=15, pady=8)

altitude = tkinter.Label(
    frame_information,
    text="📏 Altitude : 0 cm",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
altitude.grid(row=3, column=0, sticky="ew", padx=15, pady=8)

vitesse = tkinter.Label(
    frame_information,
    text="🚀 Vitesse : 0 km/h",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
vitesse.grid(row=4, column=0, sticky="ew", padx=15, pady=8)

temperature = tkinter.Label(
    frame_information,
    text="🌡️ Température : 28 °C",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
temperature.grid(row=5, column=0, sticky="ew", padx=15, pady=8)

hauteur_max = tkinter.Label(
    frame_information,
    text="🛰️ Hauteur max : 30 m",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
hauteur_max.grid(row=6, column=0, sticky="ew", padx=15, pady=8)

etat = tkinter.Label(
    frame_information,
    text="📡 État : Déconnecté",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
etat.grid(row=7, column=0, sticky="ew", padx=15, pady=8)

temps_vol = tkinter.Label(
    frame_information,
    text="⏱️ Temps de vol : 00:00",
    font=("Arial", 18),
    fg="white",
    bg="#1A2430",
    anchor="w"     # texte collé à gauche
)
temps_vol.grid(row=8, column=0, sticky="ew", padx=15, pady=8)

def actualiser_information():
    batterie.config(text=f"🔋 Batterie :{information_tello.afficher_batterie(drone.tello)}%")
    wifi.config(text=f"📶 Wi-Fi :{information_tello.afficher_wifi(drone.tello)}")
    altitude.config(text=f"📏 Altitude :{information_tello.afficher_altitude(drone.tello)} cm" )
    vitesse.config(text=f"🚀 Vitesse : {information_tello.afficher_vitesse(drone.tello)}km/h")
    temperature.config(text=f"🌡️ Température : {information_tello.afficher_temperature(drone.tello)} °C")
    hauteur_max.config(text=f"🛰️ Hauteur max : {information_tello.afficher_hauteur_max()}m")
    etat.config(text=f"📡 État : {information_tello.afficher_connexion(drone.connecte)}")
    temps_vol.config(text=f"⏱️ Temps de vol :{information_tello.afficher_temps_de_vole(drone.tello)}")
    fenetre.after(1000,actualiser_information)

fenetre.after(1000,actualiser_information)

# ==========================
# CONTRÔLE
# ==========================

controle = tkinter.Label(
    fenetre,
    text="🚁 Contrôle",
    font=("Arial", 20, "bold"),
    fg="#00BFFF",
    bg="#101820"
)
controle.grid(row=2, column=0, pady=20)

affichage_vitesse = tkinter.Label(
    fenetre,
    text="Vitesse : 0 km/h",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#101820"
)
affichage_vitesse.grid(row=3, column=0)

barre_vitesse = ttk.Progressbar(
    fenetre,
    length=300,
    maximum=100
)
barre_vitesse.grid(row=4, column=0, pady=20)

frame_controle = tkinter.Frame(
    fenetre,
    bg="#101820"
)
frame_controle.grid(row=2, column=1)


bouton_decoller = tkinter.Button(
    frame_controle,
    text="Decoller",
    bg="green",
    fg="white",
    font=("Arial", 16, "bold"),
    command=lambda: drone.decoller
)
bouton_decoller.grid(row=0,column=0)

bouton_atterir = tkinter.Button(
    frame_controle,
    text="Atterrissage",
    bg="orange",
    fg="white",
    font=("Arial", 16, "bold"),
    command = lambda:drone.atterir
)
bouton_atterir.grid(row=0,column=1)
bouton_urgence = tkinter.Button(
    frame_controle,
    text="Urgence",
    bg="red",
    fg="white",
    font=("Arial", 18, "bold"),
    command = lambda:drone.urgence
)
bouton_urgence.grid(row=1,column=0)
canvas = tkinter.Canvas(
    frame_controle,
    width=300,
    height=300,
    bg = "#1A2430"
)
canvas.grid(row=2,column=0)
canvas.create_oval(
    25, 25,
    275, 275
)


fenetre.mainloop()
