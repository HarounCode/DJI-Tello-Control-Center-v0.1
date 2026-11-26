with open("DJI_Tello_Notice_Utilisateur.txt","w",encoding="utf-8") as fichier:
    fichier.write("""# 🚁 DJI Tello Control Center v0.1

## 📘 Notice utilisateur

---

# 👋 Bienvenue

Bienvenue dans **DJI Tello Control Center v0.1**.

Cette application permet de contrôler un drone **DJI Tello** depuis un ordinateur grâce à une interface graphique développée en Python.

Le logiciel a été conçu pour offrir une expérience simple, claire et intuitive.

---

# ✨ Fonctionnalités principales

🚁 **Contrôle du drone**

Permet de gérer les déplacements du drone grâce aux commandes clavier et aux boutons de contrôle.

📷 **Flux vidéo**

Affiche en temps réel l'image provenant de la caméra du drone.

📊 **Informations du drone**

Affiche les données importantes :

* 🔋 Niveau de batterie
* 📶 Qualité de connexion Wi-Fi
* 📏 Altitude du drone
* 🚀 Vitesse actuelle

---

# 🔌 Connexion au drone

Avant d'utiliser l'application :

1. 🔋 Vérifier que le drone est suffisamment chargé.
2. 🚁 Allumer le DJI Tello.
3. 📶 Connecter votre ordinateur au réseau Wi-Fi du drone.
4. 💻 Lancer DJI Tello Control Center.

Une fois connecté, les informations du drone seront disponibles dans le panneau **📊 Informations drone**.

---

# 🎮 Contrôles

## ⌨️ Contrôle clavier

| Touche                      | Action                     |
| --------------------------- | -------------------------- |
| ⬆️ Flèche Haut              | Augmenter la vitesse       |
| 🔽 Relâchement de la touche | Ralentissement automatique |

---

## 🖱️ Contrôle souris

Le bouton :

### ⬆️ Avancer

Permet d'augmenter progressivement la vitesse du drone.

Maintenir le bouton permet une accélération continue.

Relâcher le bouton active le ralentissement automatique.

---

# 📊 Informations du drone

## 🔋 Batterie

Affiche le niveau d'énergie restant du drone.

⚠️ Une batterie faible peut réduire les performances et la durée du vol.

---

## 📶 Wi-Fi

Indique la qualité de connexion entre votre ordinateur et le drone.

Une bonne connexion permet un contrôle plus stable.

---

## 📏 Altitude

Affiche la hauteur actuelle du drone.

Cette information permet de mieux surveiller la position du drone pendant le vol.

---

## 🚀 Vitesse

Indique la vitesse actuelle utilisée par le système de contrôle.

La barre de progression permet de visualiser rapidement le niveau de vitesse.

---

# ⚠️ Consignes de sécurité

Avant chaque utilisation :

✅ Vérifier l'état du drone
✅ Vérifier le niveau de batterie 🔋
✅ Garder une zone de vol dégagée 🌳
✅ Éviter les obstacles 🏠
✅ Garder le contrôle du drone à tout moment 🎮

Ne jamais utiliser le drone dans un environnement dangereux.

---

# 🛠️ Dépannage

## ❌ Le drone ne répond pas

Vérifiez :

* 📶 La connexion Wi-Fi
* 🔋 La batterie
* 🚁 Que le drone est allumé

## ❌ Les informations ne s'affichent pas

Essayez :

* Redémarrer le drone
* Reconnecter le Wi-Fi
* Relancer l'application

---

# 📌 Informations du logiciel

🚁 Nom : DJI Tello Control Center
📦 Version : v0.1
🐍 Développé avec : Python + Tkinter

Merci d'utiliser DJI Tello Control Center ! 🚁
""")
