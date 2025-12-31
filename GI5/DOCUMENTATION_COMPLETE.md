# 📚 Documentation Complète du Projet IoT - Monitoring DHT11

## 🎯 Vue d'ensemble du projet

**Projet :** Système de monitoring IoT pour capteur DHT11 (Température & Humidité)  
**Framework :** Django 5.2.7  
**Type :** Application Web avec API REST  
**Base de données :** SQLite3  
**Personnalisé pour :** Amine

Ce projet permet de :
- Recevoir et stocker les données d'un capteur DHT11 (Arduino)
- Visualiser les données en temps réel via un dashboard web
- Détecter automatiquement les incidents (température hors plage 2-8°C)
- Gérer un système d'escalade d'incidents avec 3 niveaux d'opérateurs
- Envoyer des alertes par email, Telegram et appels téléphoniques (Twilio)

---

## 📁 Structure du Projet

```
GI5/
├── DHT/                          # Application Django principale
│   ├── __init__.py              # Initialisation du module
│   ├── admin.py                 # Configuration de l'interface admin Django
│   ├── api.py                   # Vues API REST (GET/POST)
│   ├── apps.py                  # Configuration de l'application
│   ├── models.py                # Modèles de données (Dht11, Operateur, Incident)
│   ├── serializers.py           # Sérialiseurs Django REST Framework
│   ├── urls.py                  # Routes URL de l'application
│   ├── utils.py                 # Fonctions utilitaires (alertes, escalade)
│   ├── views.py                 # Vues HTTP (pages web)
│   ├── tests.py                 # Tests unitaires
│   ├── migrations/              # Migrations de base de données
│   │   ├── 0001_initial.py
│   │   ├── 0002_operateur_incident.py
│   │   └── 0003_operateur_user.py
│   ├── management/               # Commandes de gestion personnalisées
│   │   └── commands/
│   │       └── escalader_incidents.py
│   └── static/                  # Fichiers statiques (CSS, JS)
│       ├── css/
│       │   └── dashboard.css     # Styles CSS modernes
│       └── js/
│           ├── app.js
│           └── dashboard.js     # JavaScript pour le dashboard
│
├── projet/                       # Configuration du projet Django
│   ├── __init__.py
│   ├── settings.py              # Paramètres Django (DB, apps, etc.)
│   ├── urls.py                  # URLs principales du projet
│   ├── wsgi.py                  # Configuration WSGI (déploiement)
│   └── asgi.py                  # Configuration ASGI (WebSocket)
│
├── templates/                    # Templates HTML
│   ├── Dashboard.html           # Page d'accueil principale
│   ├── login.html               # Page de connexion
│   ├── incidents.html           # Archives des incidents
│   ├── graph_temp.html          # Graphique température
│   ├── graph_hum.html           # Graphique humidité
│   ├── show.html
│   ├── admin/
│   │   └── dht11_graphs.html    # Graphiques dans l'admin
│   └── gestion_incidents/
│       ├── liste.html           # Liste des incidents (opérateurs)
│       └── detail.html          # Détail d'un incident
│
├── venv/                         # Environnement virtuel Python
├── static/                       # Dossier statique global (optionnel)
├── db.sqlite3                    # Base de données SQLite
│
├── manage.py                     # Script de gestion Django
├── requirement.txt               # Dépendances Python
│
├── Scripts de configuration:
│   ├── creer_operateurs.py      # Créer les opérateurs initiaux
│   ├── lier_operateurs_users.py # Lier opérateurs aux utilisateurs Django
│   ├── create_superuser.py      # Créer un superutilisateur
│   └── personnaliser_projet_amine.py  # Script de personnalisation
│
├── Scripts de lancement:
│   ├── lancer.ps1               # Script PowerShell
│   └── lancer.bat               # Script batch Windows
│
└── Documentation:
    ├── README.md
    ├── CONFIGURATION_ARDUINO.md
    ├── CREER_ADMIN.md
    ├── GESTION_INCIDENTS.md
    ├── SYSTEME_OPERATEURS.md
    ├── ESCALADE_AUTOMATIQUE.md
    ├── ESCALADE_3_INCIDENTS.md
    ├── EXPLICATION_PERMISSIONS.md
    ├── PERSONNALISATION_AMINE.md
    ├── URLS_DU_PROJET.md
    └── DOCUMENTATION_COMPLETE.md (ce fichier)
```

---

## 🔧 Fichiers Nécessaires et Leur Rôle

### 1. Configuration Django (`projet/`)

#### `projet/settings.py`
**Rôle :** Configuration principale de Django
- **SECRET_KEY** : Clé secrète pour la sécurité (à changer en production)
- **DEBUG** : Mode debug (True en développement)
- **ALLOWED_HOSTS** : Hôtes autorisés
- **INSTALLED_APPS** : Applications installées (DHT, rest_framework)
- **DATABASES** : Configuration SQLite3
- **STATIC_URL** : URL pour les fichiers statiques
- **EMAIL_*** : Configuration SMTP Gmail pour les alertes
- **TELEGRAM_BOT_TOKEN** : Token du bot Telegram
- **LOGIN_URL** : URL de connexion

#### `projet/urls.py`
**Rôle :** Routage principal des URLs
- Inclut les URLs de l'application DHT
- Route `/admin/` vers l'interface admin Django

#### `projet/wsgi.py` & `projet/asgi.py`
**Rôle :** Configuration pour le déploiement (serveur web)

---

### 2. Application DHT (`DHT/`)

#### `DHT/models.py`
**Rôle :** Définition des modèles de données

**Modèles :**
1. **Dht11** : Données du capteur
   - `temp` : Température (FloatField)
   - `hum` : Humidité (FloatField)
   - `dt` : Date/heure (DateTimeField, auto_now_add)

2. **Operateur** : Opérateurs qui gèrent les incidents
   - `nom` : Nom de l'opérateur
   - `email` : Email de contact
   - `telephone` : Numéro de téléphone
   - `ordre_escalade` : Niveau d'escalade (1, 2 ou 3)
   - `actif` : Statut actif/inactif
   - `user` : Lien OneToOne avec User Django (authentification)

3. **Incident** : Incidents de température
   - `dht11` : ForeignKey vers Dht11
   - `temperature` : Température qui a déclenché l'incident
   - `type_incident` : 'trop_bas' (< 2°C) ou 'trop_haut' (> 8°C)
   - `statut` : 'ouvert', 'en_cours', 'resolu', 'ferme'
   - `operateur_actuel` : Opérateur actuellement assigné
   - `operateur_initial` : Opérateur initialement assigné
   - `tentatives_operateur1/2/3` : Compteurs de tentatives
   - `commentaires` : Commentaires sur l'incident
   - `accuse_reception` : Booléen pour l'accusé de réception
   - `date_creation`, `date_modification`, `date_resolution`

#### `DHT/views.py`
**Rôle :** Vues HTTP pour les pages web

**Vues principales :**
- `dashboard()` : Page d'accueil avec cartes de données
- `login_view()` : Page de connexion
- `logout_view()` : Déconnexion
- `graph_temp()` : Page graphique température
- `graph_hum()` : Page graphique humidité
- `incidents()` : Archives des incidents
- `latest_json()` : API JSON pour la dernière mesure
- `liste_incidents()` : Liste des incidents (opérateurs)
- `detail_incident()` : Détail d'un incident
- `accuser_reception_incident()` : Accuser réception
- `ajouter_commentaire_incident()` : Ajouter un commentaire
- `resoudre_incident()` : Résoudre un incident
- `traiter_incident_vue()` : Traiter un incident

#### `DHT/api.py`
**Rôle :** API REST pour recevoir/envoyer des données

**Endpoints :**
1. **GET `/api/`** : Liste toutes les données
   - Paramètres : `?start=YYYY-MM-DD&end=YYYY-MM-DD`
   - Retourne : JSON avec toutes les données filtrées

2. **POST `/api/post/`** : Envoie de nouvelles données
   - Body JSON : `{"temp": 25.5, "hum": 60.0}`
   - Actions automatiques :
     - Détection d'incidents (temp < 2°C ou > 8°C)
     - Envoi d'alertes si temp > 20°C (email, Telegram, Twilio)
     - Vérification d'escalade automatique

#### `DHT/utils.py`
**Rôle :** Fonctions utilitaires

**Fonctions principales :**
- `send_telegram(text)` : Envoie un message Telegram
- `send_call_alert(temp)` : Passe un appel Twilio
- `detecter_incident(dht11_instance)` : Détecte et crée un incident
- `traiter_incident(incident, operateur)` : Traite un incident
- `accuser_reception(incident, operateur)` : Accuse réception
- `escalader_incident(incident)` : Escalade vers l'opérateur suivant
- `verifier_escalade_automatique(incident, delai_minutes)` : Escalade basée sur le temps
- `notifier_operateurs(incident, message)` : Notifie tous les opérateurs par email

#### `DHT/serializers.py`
**Rôle :** Sérialisation des données pour l'API REST
- `DHT11serialize` : Sérialise le modèle Dht11

#### `DHT/admin.py`
**Rôle :** Configuration de l'interface admin Django
- Enregistre les modèles dans l'admin
- Personnalise l'affichage et les actions
- Ajoute des graphiques dans l'admin

#### `DHT/urls.py`
**Rôle :** Routes URL de l'application
- Définit toutes les URLs accessibles
- Associe les URLs aux vues

#### `DHT/migrations/`
**Rôle :** Migrations de base de données
- `0001_initial.py` : Création initiale des tables
- `0002_operateur_incident.py` : Ajout des modèles Operateur et Incident
- `0003_operateur_user.py` : Ajout du lien User vers Operateur

---

### 3. Templates HTML (`templates/`)

#### `Dashboard.html`
**Rôle :** Page d'accueil principale
- Affiche 4 cartes : Température, Humidité, Incidents, Test API
- Met à jour les données en temps réel via JavaScript
- Design moderne avec icônes Font Awesome

#### `login.html`
**Rôle :** Page de connexion
- Formulaire de connexion pour administrateurs/opérateurs
- Design glassmorphism moderne

#### `incidents.html`
**Rôle :** Archives des incidents
- Tableau avec toutes les données DHT11
- Badges colorés selon le statut (Normal/Alerte basse/Alerte haute)
- Chargement des données via API JavaScript

#### `graph_temp.html` & `graph_hum.html`
**Rôle :** Graphiques historiques
- Graphiques Chart.js interactifs
- Filtres par date
- Design moderne dans des cartes

#### `gestion_incidents/liste.html`
**Rôle :** Interface de gestion pour opérateurs
- Liste des incidents avec filtres
- Actions : accuser réception, commenter, résoudre, traiter
- Vérification des permissions

#### `gestion_incidents/detail.html`
**Rôle :** Détail d'un incident
- Affichage complet des informations
- Formulaire de commentaires
- Actions disponibles selon les permissions

---

### 4. Fichiers Statiques (`DHT/static/`)

#### `css/dashboard.css`
**Rôle :** Styles CSS modernes
- Palette de couleurs personnalisée (Indigo/Violet/Rose)
- Design responsive
- Animations et transitions
- Effets glassmorphism
- Typographie Poppins

#### `js/dashboard.js`
**Rôle :** JavaScript pour le dashboard
- Récupération des données en temps réel
- Mise à jour automatique des cartes
- Gestion du formulaire API POST

#### `js/app.js`
**Rôle :** JavaScript général de l'application

---

### 5. Scripts de Configuration

#### `creer_operateurs.py`
**Rôle :** Créer les 3 opérateurs initiaux
- Crée les opérateurs avec ordre d'escalade 1, 2, 3
- Personnalisé pour "Amine"

#### `lier_operateurs_users.py`
**Rôle :** Lier les opérateurs aux utilisateurs Django
- Crée des utilisateurs Django pour chaque opérateur
- Lie les opérateurs aux utilisateurs
- Mot de passe par défaut : `amine123`

#### `create_superuser.py`
**Rôle :** Créer un superutilisateur Django
- Crée un admin avec valeurs par défaut
- Peut être personnalisé avec arguments

#### `personnaliser_projet_amine.py`
**Rôle :** Personnalisation complète du projet
- Supprime tous les anciens utilisateurs/opérateurs
- Crée de nouveaux opérateurs et utilisateurs "Amine"
- Crée un superutilisateur "amine_admin"

---

### 6. Scripts de Lancement

#### `lancer.ps1` (PowerShell)
**Rôle :** Script de lancement pour PowerShell
- Active l'environnement virtuel
- Applique les migrations
- Lance le serveur Django

#### `lancer.bat` (CMD)
**Rôle :** Script de lancement pour CMD
- Même fonctionnalité que `lancer.ps1` mais pour CMD

---

### 7. Fichiers de Configuration

#### `manage.py`
**Rôle :** Script de gestion Django
- Point d'entrée pour toutes les commandes Django
- `python manage.py runserver` : Lance le serveur
- `python manage.py migrate` : Applique les migrations
- `python manage.py createsuperuser` : Crée un admin

#### `requirement.txt`
**Rôle :** Liste des dépendances Python
- Django 5.2.7
- djangorestframework 3.16.1
- twilio 9.3.6
- asgiref, sqlparse, tzdata, typing_extensions

#### `db.sqlite3`
**Rôle :** Base de données SQLite
- Contient toutes les données (Dht11, Operateur, Incident, Users)
- Créée automatiquement lors des migrations

---

## 🔄 Flux de Fonctionnement

### 1. Réception de données (Arduino → Django)

```
Arduino → POST /api/post/ → DHT/api.py → Dht11.objects.create()
         ↓
    Détection incident (utils.detecter_incident)
         ↓
    Si temp < 2°C ou > 8°C → Création Incident
         ↓
    Assignation à Opérateur 1
         ↓
    Notification email à tous les opérateurs
```

### 2. Gestion d'incidents

```
Incident créé → Assigné à Opérateur 1
         ↓
    Opérateur 1 traite → 3 tentatives max
         ↓
    Si non résolu → Escalade vers Opérateur 2
         ↓
    Opérateur 2 traite → 3 tentatives max
         ↓
    Si non résolu → Escalade vers Opérateur 3
         ↓
    Opérateur 3 traite → Résolution finale
```

### 3. Escalade automatique

```
Incident non traité pendant 30 minutes
         ↓
    Escalade automatique vers opérateur suivant
         ↓
    Notification email à tous les opérateurs
```

### 4. Alertes (temp > 20°C)

```
Température > 20°C détectée
         ↓
    Envoi email (SMTP Gmail)
         ↓
    Envoi message Telegram
         ↓
    Appel téléphonique Twilio (si configuré)
```

---

## 🔐 Système d'Authentification

### Utilisateurs

1. **Superutilisateurs (Admin)**
   - `admin` / `admin123`
   - `amine_admin` / `amine123`
   - Accès complet à l'admin Django
   - Peuvent modifier tous les incidents

2. **Opérateurs**
   - `amine_operateur1` / `amine123`
   - `amine_operateur2` / `amine123`
   - `amine_operateur3` / `amine123`
   - Peuvent modifier uniquement leurs incidents assignés

### Permissions

- **Opérateur assigné** : Peut modifier son incident
- **Autre opérateur** : Lecture seule
- **Superutilisateur** : Accès complet

---

## 📡 API REST

### GET `/api/`
**Description :** Récupère toutes les données
**Paramètres :**
- `start` (optionnel) : Date de début (YYYY-MM-DD)
- `end` (optionnel) : Date de fin (YYYY-MM-DD)

**Exemple :**
```
GET /api/?start=2024-01-01&end=2024-12-31
```

**Réponse :**
```json
{
  "data": [
    {
      "id": 1,
      "temp": 25.5,
      "hum": 60.0,
      "dt": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### POST `/api/post/`
**Description :** Envoie de nouvelles données
**Body :**
```json
{
  "temp": 25.5,
  "hum": 60.0
}
```

**Réponse :**
```json
{
  "id": 1,
  "temp": 25.5,
  "hum": 60.0,
  "dt": "2024-01-15T10:30:00Z"
}
```

### GET `/latest/`
**Description :** Dernière mesure avec temps écoulé
**Réponse :**
```json
{
  "temperature": 25.5,
  "humidity": 60.0,
  "minutes_since_last": 5,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

## 🚀 Installation et Démarrage

### 1. Prérequis
- Python 3.8+
- pip

### 2. Installation
```bash
# Activer l'environnement virtuel
.\venv\Scripts\Activate.ps1  # PowerShell
# ou
venv\Scripts\activate.bat     # CMD

# Installer les dépendances
pip install -r requirement.txt

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python create_superuser.py
# ou
python manage.py createsuperuser

# Créer les opérateurs
python creer_operateurs.py

# Lier les opérateurs aux utilisateurs
python lier_operateurs_users.py
```

### 3. Lancement
```bash
# Option 1 : Script PowerShell
.\lancer.ps1

# Option 2 : Script Batch
lancer.bat

# Option 3 : Manuel
python manage.py runserver
```

### 4. Accès
- **Dashboard :** http://127.0.0.1:8000/
- **Admin :** http://127.0.0.1:8000/admin/
- **API :** http://127.0.0.1:8000/api/

---

## 📊 Base de Données

### Tables

1. **django_dht11** : Données du capteur
2. **django_operateur** : Opérateurs
3. **django_incident** : Incidents
4. **auth_user** : Utilisateurs Django
5. **django_session** : Sessions utilisateurs
6. **django_migrations** : Historique des migrations

---

## 🎨 Design et Interface

### Palette de couleurs
- **Primaire :** #6366f1 (Indigo)
- **Secondaire :** #8b5cf6 (Violet)
- **Accent :** #ec4899 (Rose)
- **Succès :** #10b981 (Vert)
- **Danger :** #ef4444 (Rouge)
- **Info :** #06b6d4 (Cyan)

### Technologies frontend
- **CSS :** Design moderne avec animations
- **JavaScript :** Chart.js pour les graphiques
- **Font Awesome :** Icônes
- **Google Fonts :** Poppins (typographie)

---

## 📝 Notes Importantes

1. **Sécurité :**
   - Changer SECRET_KEY en production
   - Désactiver DEBUG en production
   - Configurer ALLOWED_HOSTS correctement

2. **Configuration :**
   - Modifier les emails dans `settings.py`
   - Configurer Telegram et Twilio si nécessaire
   - Changer les mots de passe par défaut

3. **Base de données :**
   - SQLite3 pour le développement
   - Utiliser PostgreSQL/MySQL en production

4. **Déploiement :**
   - Utiliser WSGI (Gunicorn) ou ASGI (Daphne)
   - Configurer un serveur web (Nginx)
   - Utiliser une base de données de production

---

## 🔗 URLs Principales

- `/` : Dashboard
- `/login/` : Connexion
- `/logout/` : Déconnexion
- `/graph_temp/` : Graphique température
- `/graph_hum/` : Graphique humidité
- `/incidents/` : Archives incidents
- `/gestion-incidents/` : Gestion incidents (opérateurs)
- `/api/` : API GET données
- `/api/post/` : API POST données
- `/latest/` : Dernière mesure
- `/admin/` : Interface admin Django

---

## 📚 Documentation Supplémentaire

Consultez les fichiers suivants pour plus de détails :
- `README.md` : Guide de démarrage rapide
- `SYSTEME_OPERATEURS.md` : Système de gestion des opérateurs
- `GESTION_INCIDENTS.md` : Gestion des incidents
- `ESCALADE_AUTOMATIQUE.md` : Système d'escalade
- `URLS_DU_PROJET.md` : Liste complète des URLs
- `PERSONNALISATION_AMINE.md` : Personnalisations effectuées

---

**Version :** 1.0  
**Dernière mise à jour :** 2024  
**Auteur :** Personnalisé pour Amine


