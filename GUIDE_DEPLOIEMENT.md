# 🚀 GUIDE DÉPLOIEMENT — LE GLAUDE TERMINAL
## Mettre ton dashboard en ligne en 15 minutes (ZÉRO code !)

---

## ÉTAPE 1 — Créer un compte GitHub (2 min)

1. Va sur → https://github.com
2. Clique sur **"Sign up"** (bouton vert en haut à droite)
3. Entre ton email, un mot de passe, un pseudo
4. Vérifie ton email
5. ✅ Compte créé !

---

## ÉTAPE 2 — Créer ton projet sur GitHub (3 min)

1. Une fois connecté sur GitHub, clique sur le **"+"** en haut à droite
2. Clique sur **"New repository"**
3. Nom du dépôt : `glaude-terminal`
4. Coche **"Public"**
5. Clique **"Create repository"**
6. Sur la page qui apparaît, clique sur **"uploading an existing file"**
7. **Glisse-dépose** les fichiers suivants dans la zone :
   - `app.py`
   - `requirements.txt`
   - `Procfile`
   - Le dossier `templates/` avec `index.html` dedans
8. Clique **"Commit changes"** (bouton vert en bas)
9. ✅ Code en ligne !

---

## ÉTAPE 3 — Déployer sur Render (5 min)

1. Va sur → https://render.com
2. Clique **"Get Started for Free"**
3. Clique **"Continue with GitHub"** → autorise Render
4. Clique **"New +"** → **"Web Service"**
5. Sélectionne ton repo `glaude-terminal`
6. Remplis les champs :
   - **Name** : `glaude-terminal`
   - **Runtime** : `Python 3`
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `gunicorn app:app`
   - **Instance Type** : `Free`
7. Clique **"Create Web Service"**
8. Attends 2-3 minutes que ça se déploie (barre de progression)
9. ✅ Ton URL apparaît en haut : `https://glaude-terminal.onrender.com`

---

## ÉTAPE 4 — Accéder à ton dashboard

- **Sur PC** : ouvre l'URL dans Chrome/Firefox
- **Sur téléphone** : même URL, ça marche aussi !
- **Configurer Telegram** : clique ⚙ TELEGRAM en haut à droite du dashboard

---

## ⚠️ NOTE IMPORTANTE

Sur le plan gratuit de Render, le serveur **s'endort** après 15 minutes d'inactivité.
La première visite après une pause peut prendre 30-60 secondes à charger.

**Pour éviter ça** (optionnel) : crée un compte sur https://uptimerobot.com
→ Configure un "monitor" qui ping ton URL toutes les 5 minutes → le serveur reste toujours actif !

---

## 🆘 Si tu bloques quelque part

Envoie-moi une capture d'écran et je t'aide étape par étape !
