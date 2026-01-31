# 🌿 Centre de Kinésiologie Granville

Site web professionnel pour un centre de médecine douce (kinésiologie) développé avec Flask.

## 🎨 Caractéristiques

- ✅ Design responsive premium (vert nature + jaune pollen)
- ✅ Pages dynamiques (Accueil, Centre, Praticiens, Contact)
- ✅ Carte OpenStreetMap interactive
- ✅ Formulaire de contact avec validation
- ✅ Animations smooth et UX soignée
- ✅ SEO optimisé
- ✅ Code propre et évolutif

## 📁 Structure du Projet

```
projet_kinesio/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── main.js
│   │   └── images/
│   │       ├── praticien1.jpg (à ajouter)
│   │       ├── praticien2.jpg (à ajouter)
│   │       ├── kinesio-illustration.jpg (à ajouter)
│   │       └── centre-exterieur.jpg (à ajouter)
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── centre.html
│       ├── praticiens.html
│       └── contact.html
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

## 🚀 Installation Locale

### 1. Prérequis
- Python 3.8+
- pip
- virtualenv (recommandé)

### 2. Cloner et installer

```bash
# Créer un environnement virtuel
python3 -m venv venv

# Activer l'environnement
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration

Modifier `config.py` avec les vraies informations :
```python
CENTRE_NAME = "Votre nom de centre"
CENTRE_ADDRESS = "Votre adresse"
CENTRE_PHONE = "Votre téléphone"
CENTRE_EMAIL = "votre@email.fr"
CENTRE_LAT = 48.xxxx  # Coordonnées GPS exactes
CENTRE_LON = -1.xxxx
```

### 4. Ajouter les images

Placer dans `app/static/images/` :
- `praticien1.jpg` (photo praticien 1)
- `praticien2.jpg` (photo praticien 2)
- `kinesio-illustration.jpg` (image d'illustration)
- `centre-exterieur.jpg` (photo du centre)

**Format recommandé** : JPEG, 1200x800px, optimisées (<200KB)

### 5. Lancer le serveur

```bash
python run.py
```

Accéder au site : `http://localhost:5000`

---

## 🌐 Déploiement en Production

### Option 1 : Serveur Ubuntu avec Nginx + Gunicorn

#### 1. Installer les dépendances sur le serveur

```bash
# Mise à jour système
sudo apt update && sudo apt upgrade -y

# Installer Python et outils
sudo apt install python3 python3-pip python3-venv nginx -y

# Installer Gunicorn
pip3 install gunicorn
```

#### 2. Transférer le projet

```bash
# Via SCP (depuis votre machine locale)
scp -r projet_kinesio/ user@votre-serveur:/var/www/

# Ou via Git
cd /var/www/
git clone https://github.com/votre-repo/projet_kinesio.git
```

#### 3. Créer l'environnement virtuel sur le serveur

```bash
cd /var/www/projet_kinesio
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### 4. Créer un service systemd pour Gunicorn

Créer `/etc/systemd/system/kinesio.service` :

```ini
[Unit]
Description=Gunicorn instance pour Centre Kinesiologie
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/projet_kinesio
Environment="PATH=/var/www/projet_kinesio/venv/bin"
ExecStart=/var/www/projet_kinesio/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:8000 run:app

[Install]
WantedBy=multi-user.target
```

```bash
# Démarrer le service
sudo systemctl start kinesio
sudo systemctl enable kinesio
sudo systemctl status kinesio
```

#### 5. Configurer Nginx

Créer `/etc/nginx/sites-available/kinesio` :

```nginx
server {
    listen 80;
    server_name votre-domaine.fr www.votre-domaine.fr;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/projet_kinesio/app/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

```bash
# Activer le site
sudo ln -s /etc/nginx/sites-available/kinesio /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 6. Installer HTTPS avec Let's Encrypt

```bash
# Installer Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obtenir le certificat SSL
sudo certbot --nginx -d votre-domaine.fr -d www.votre-domaine.fr

# Renouvellement automatique (déjà configuré par défaut)
sudo certbot renew --dry-run
```

#### 7. Optimisations de sécurité

```bash
# Firewall
sudo ufw allow 'Nginx Full'
sudo ufw enable

# Permissions
sudo chown -R www-data:www-data /var/www/projet_kinesio
sudo chmod -R 755 /var/www/projet_kinesio
```

---

### Option 2 : Déploiement rapide avec PythonAnywhere

1. Créer un compte sur [PythonAnywhere](https://www.pythonanywhere.com)
2. Aller dans "Web" → "Add a new web app"
3. Choisir Flask + Python 3.x
4. Uploader votre code via "Files"
5. Configurer le `WSGI file` :

```python
import sys
path = '/home/votre_user/projet_kinesio'
if path not in sys.path:
    sys.path.append(path)

from run import app as application
```

6. Recharger l'application

**Note** : Version gratuite limitée, pas de domaine personnalisé

---

### Option 3 : Docker (pour faciliter les migrations)

Créer `Dockerfile` :

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "run:app"]
```

Créer `docker-compose.yml` :

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "5000:5000"
    volumes:
      - ./app:/app/app
    environment:
      - FLASK_ENV=production
```

Lancer :
```bash
docker-compose up -d
```

---

## 📧 Configuration Email (pour formulaire de contact)

### Option 1 : Gmail SMTP

Dans `config.py` ou `.env` :

```python
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'votre_email@gmail.com'
MAIL_PASSWORD = 'mot_de_passe_application'  # Pas votre mot de passe Gmail !
```

**Créer un mot de passe d'application** :
1. Compte Google → Sécurité
2. Validation en deux étapes (activer si nécessaire)
3. Mots de passe des applications
4. Générer un mot de passe pour "Autre"

### Option 2 : Service tiers (SendGrid, Mailgun)

Plus fiable pour la production. Exemple avec SendGrid :

```bash
pip install sendgrid
```

Modifier `routes.py` pour utiliser l'API SendGrid.

---

## 🔍 SEO et Google Search Console

### 1. Créer `sitemap.xml`

Créer `app/static/sitemap.xml` :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://votre-domaine.fr/</loc>
    <lastmod>2024-01-15</lastmod>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://votre-domaine.fr/centre</loc>
    <lastmod>2024-01-15</lastmod>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://votre-domaine.fr/praticiens</loc>
    <lastmod>2024-01-15</lastmod>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://votre-domaine.fr/contact</loc>
    <lastmod>2024-01-15</lastmod>
    <priority>0.7</priority>
  </url>
</urlset>
```

### 2. Créer `robots.txt`

Créer `app/static/robots.txt` :

```
User-agent: *
Allow: /
Sitemap: https://votre-domaine.fr/sitemap.xml
```

### 3. Ajouter les routes dans `routes.py`

```python
@bp.route('/sitemap.xml')
def sitemap():
    return send_from_directory('static', 'sitemap.xml')

@bp.route('/robots.txt')
def robots():
    return send_from_directory('static', 'robots.txt')
```

### 4. Google Search Console

1. Aller sur [Google Search Console](https://search.google.com/search-console)
2. Ajouter une propriété (votre domaine)
3. Vérifier la propriété (via DNS ou fichier HTML)
4. Soumettre le sitemap : `https://votre-domaine.fr/sitemap.xml`

---

## 📊 Analytics

### Google Analytics 4

Ajouter avant `</head>` dans `base.html` :

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

---

## 🛠️ Maintenance

### Sauvegardes automatiques

Créer un script `backup.sh` :

```bash
#!/bin/bash
DATE=$(date +%Y-%m-%d)
tar -czf /backups/kinesio-$DATE.tar.gz /var/www/projet_kinesio
find /backups -name "kinesio-*.tar.gz" -mtime +30 -delete
```

Ajouter au cron :
```bash
crontab -e
# Sauvegarde quotidienne à 2h du matin
0 2 * * * /path/to/backup.sh
```

### Monitoring

Installer Uptime Kuma ou utiliser des services comme UptimeRobot pour surveiller la disponibilité du site.

---

## 🐛 Dépannage

### Le site ne démarre pas
```bash
# Vérifier les logs Gunicorn
sudo journalctl -u kinesio -n 50

# Vérifier les logs Nginx
sudo tail -f /var/log/nginx/error.log
```

### Problème de permissions
```bash
sudo chown -R www-data:www-data /var/www/projet_kinesio
```

### La carte OSM ne s'affiche pas
Vérifier que Leaflet CSS/JS sont bien chargés (pas de bloqueur de pubs).

---

## 📝 TODO Évolutions Futures

- [ ] Système de prise de rendez-vous en ligne
- [ ] Espace praticien avec login
- [ ] Blog pour articles SEO
- [ ] Multilingue (FR/EN)
- [ ] PWA (Progressive Web App)
- [ ] Base de données PostgreSQL pour gérer les praticiens dynamiquement

---

## 📞 Support

Pour toute question :
- Email du développeur : votre@email.fr
- Documentation Flask : https://flask.palletsprojects.com/

---

## 📄 Licence

Propriétaire - Centre de Kinésiologie Granville © 2024