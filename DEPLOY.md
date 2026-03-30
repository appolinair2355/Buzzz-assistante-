# Guide de déploiement — Bot Sossou

## Variables d'environnement obligatoires

| Variable | Description |
|---|---|
| `TELEGRAM_API_ID` | ID API Telegram (my.telegram.org) |
| `TELEGRAM_API_HASH` | Hash API Telegram |
| `TELEGRAM_BOT_TOKEN` | Token du bot de contrôle (BotFather) |
| `ADMIN_ID` | Votre ID Telegram numérique |
| `TELEGRAM_SESSION` | Chaîne de session Telethon |
| `GOOGLE_API_KEY` | Clé API Google Gemini |

---

## Railway (recommandé — gratuit)

1. Créez un compte sur [railway.app](https://railway.app)
2. Cliquez **New Project → Deploy from GitHub** (uploadez le dossier)
   - OU cliquez **New Project → Deploy from local** et glissez le dossier zip
3. Dans les **Variables d'environnement**, copiez les valeurs du fichier `.env.example`
4. Le bot démarre automatiquement

---

## Render (gratuit)

1. Créez un compte sur [render.com](https://render.com)
2. Cliquez **New → Web Service → Upload files**
3. Uploadez le zip du projet
4. Dans **Environment**, ajoutez toutes les variables de `.env.example`
5. Cliquez **Deploy**

---

## VPS / Serveur Linux

```bash
# 1. Copier les fichiers sur le serveur
scp -r . user@votre-serveur:/home/user/sossou-bot/

# 2. Installer Python et les dépendances
apt install python3 python3-pip -y
cd /home/user/sossou-bot
pip3 install -r requirements.txt

# 3. Configurer les variables d'environnement
cp .env.example .env
nano .env  # Remplissez vos valeurs

# 4. Lancer avec screen (persistant même si vous déconnectez)
screen -S sossou-bot
export $(cat .env | xargs)
python3 main.py
# Ctrl+A puis D pour détacher

# OU avec systemd (démarrage automatique)
```

**Service systemd :**
```ini
[Unit]
Description=Sossou Bot
After=network.target

[Service]
WorkingDirectory=/home/user/sossou-bot
EnvironmentFile=/home/user/sossou-bot/.env
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## Heroku

```bash
# 1. Installer Heroku CLI
heroku create sossou-bot
git push heroku main

# 2. Variables d'environnement
heroku config:set GOOGLE_API_KEY=votre_cle
heroku config:set TELEGRAM_SESSION=votre_session
# (répéter pour chaque variable)

heroku ps:scale web=1
```

---

## Régénérer la session Telegram

Si vous changez de serveur et la session expire :

```bash
python3 generate_session.py
```

Entrez votre numéro de téléphone et le code reçu.
La nouvelle chaîne de session s'affiche — mettez-la dans `TELEGRAM_SESSION`.

---

## Fichiers de données

- `config.json` — Configuration du bot (credentials, paramètres IA)
- `secretary.json` — Historique des conversations du secrétariat

Ces fichiers sont **automatiquement créés** au premier démarrage si absents.
