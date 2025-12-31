# 📋 Liste des Fichiers Nécessaires pour le Projet

## ✅ Fichiers OBLIGATOIRES (Sans eux, le projet ne fonctionne pas)

### 1. Configuration Django (projet/)
- ✅ `projet/__init__.py` - Initialisation du module
- ✅ `projet/settings.py` - **CRITIQUE** : Configuration principale
- ✅ `projet/urls.py` - Routage des URLs
- ✅ `projet/wsgi.py` - Configuration WSGI
- ✅ `projet/asgi.py` - Configuration ASGI

### 2. Application DHT (DHT/)
- ✅ `DHT/__init__.py` - Initialisation
- ✅ `DHT/models.py` - **CRITIQUE** : Modèles de données
- ✅ `DHT/views.py` - **CRITIQUE** : Vues HTTP
- ✅ `DHT/api.py` - **CRITIQUE** : API REST
- ✅ `DHT/urls.py` - **CRITIQUE** : Routes URL
- ✅ `DHT/admin.py` - Interface admin
- ✅ `DHT/serializers.py` - Sérialisation API
- ✅ `DHT/utils.py` - **CRITIQUE** : Fonctions utilitaires (alertes, escalade)
- ✅ `DHT/apps.py` - Configuration app
- ✅ `DHT/migrations/` - **CRITIQUE** : Migrations DB
  - ✅ `0001_initial.py`
  - ✅ `0002_operateur_incident.py`
  - ✅ `0003_operateur_user.py`

### 3. Templates HTML (templates/)
- ✅ `templates/Dashboard.html` - Page principale
- ✅ `templates/login.html` - Connexion
- ✅ `templates/incidents.html` - Archives
- ✅ `templates/graph_temp.html` - Graphique température
- ✅ `templates/graph_hum.html` - Graphique humidité
- ✅ `templates/gestion_incidents/liste.html` - Liste incidents
- ✅ `templates/gestion_incidents/detail.html` - Détail incident

### 4. Fichiers Statiques (DHT/static/)
- ✅ `DHT/static/css/dashboard.css` - **CRITIQUE** : Styles CSS
- ✅ `DHT/static/js/dashboard.js` - **CRITIQUE** : JavaScript dashboard
- ✅ `DHT/static/js/app.js` - JavaScript général

### 5. Fichiers Racine
- ✅ `manage.py` - **CRITIQUE** : Script Django
- ✅ `requirement.txt` - **CRITIQUE** : Dépendances Python
- ✅ `db.sqlite3` - Base de données (créée automatiquement)

---

## 🔧 Fichiers UTILES (Améliorent le fonctionnement)

### Scripts de Configuration
- 🔧 `creer_operateurs.py` - Créer les opérateurs
- 🔧 `lier_operateurs_users.py` - Lier opérateurs/users
- 🔧 `create_superuser.py` - Créer admin
- 🔧 `personnaliser_projet_amine.py` - Personnalisation

### Scripts de Lancement
- 🔧 `lancer.ps1` - Script PowerShell
- 🔧 `lancer.bat` - Script Batch

### Commandes de Gestion
- 🔧 `DHT/management/commands/escalader_incidents.py` - Commande escalade

---

## 📚 Fichiers Documentation (Optionnels mais recommandés)

- 📖 `README.md` - Guide de démarrage
- 📖 `DOCUMENTATION_COMPLETE.md` - Documentation complète
- 📖 `URLS_DU_PROJET.md` - Liste des URLs
- 📖 `SYSTEME_OPERATEURS.md` - Système opérateurs
- 📖 `GESTION_INCIDENTS.md` - Gestion incidents
- 📖 `ESCALADE_AUTOMATIQUE.md` - Escalade
- 📖 `PERSONNALISATION_AMINE.md` - Personnalisations
- 📖 `FICHIERS_NECESSAIRES.md` - Ce fichier

---

## 🗂️ Structure Minimale Requise

```
GI5/
├── projet/
│   ├── __init__.py
│   ├── settings.py          ⚠️ CRITIQUE
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── DHT/
│   ├── __init__.py
│   ├── models.py            ⚠️ CRITIQUE
│   ├── views.py             ⚠️ CRITIQUE
│   ├── api.py                ⚠️ CRITIQUE
│   ├── urls.py               ⚠️ CRITIQUE
│   ├── utils.py              ⚠️ CRITIQUE
│   ├── admin.py
│   ├── serializers.py
│   ├── apps.py
│   ├── migrations/           ⚠️ CRITIQUE
│   │   ├── __init__.py
│   │   ├── 0001_initial.py
│   │   ├── 0002_operateur_incident.py
│   │   └── 0003_operateur_user.py
│   └── static/
│       ├── css/
│       │   └── dashboard.css  ⚠️ CRITIQUE
│       └── js/
│           └── dashboard.js   ⚠️ CRITIQUE
│
├── templates/
│   ├── Dashboard.html        ⚠️ CRITIQUE
│   ├── login.html
│   ├── incidents.html
│   ├── graph_temp.html
│   ├── graph_hum.html
│   └── gestion_incidents/
│       ├── liste.html
│       └── detail.html
│
├── manage.py                  ⚠️ CRITIQUE
├── requirement.txt            ⚠️ CRITIQUE
└── db.sqlite3                 (créé automatiquement)
```

---

## ⚠️ Fichiers à NE PAS Supprimer

### CRITIQUES (Le projet ne fonctionnera pas sans eux)
1. `projet/settings.py` - Configuration Django
2. `DHT/models.py` - Modèles de données
3. `DHT/views.py` - Vues HTTP
4. `DHT/api.py` - API REST
5. `DHT/urls.py` - Routes
6. `DHT/utils.py` - Fonctions utilitaires
7. `DHT/migrations/` - Migrations base de données
8. `manage.py` - Script Django
9. `requirement.txt` - Dépendances
10. `templates/Dashboard.html` - Page principale
11. `DHT/static/css/dashboard.css` - Styles
12. `DHT/static/js/dashboard.js` - JavaScript

### IMPORTANTS (Fonctionnalités réduites sans eux)
- `DHT/admin.py` - Pas d'interface admin
- `templates/login.html` - Pas de page de connexion
- `DHT/serializers.py` - API ne fonctionne pas
- Scripts de configuration - Doivent créer manuellement

---

## 📦 Dépendances Externes

### Python Packages (requirement.txt)
- Django 5.2.7
- djangorestframework 3.16.1
- twilio 9.3.6
- asgiref 3.10.0
- sqlparse 0.5.3
- tzdata 2025.2
- typing_extensions 4.15.0

### CDN (Chargés depuis Internet)
- Font Awesome 6.4.0 (icônes)
- Chart.js (graphiques)
- Google Fonts - Poppins (police)

---

## 🔍 Vérification des Fichiers

### Commande pour vérifier les fichiers critiques
```bash
# Vérifier que tous les fichiers critiques existent
python -c "
import os
files = [
    'projet/settings.py',
    'DHT/models.py',
    'DHT/views.py',
    'DHT/api.py',
    'DHT/urls.py',
    'DHT/utils.py',
    'manage.py',
    'requirement.txt',
    'templates/Dashboard.html',
    'DHT/static/css/dashboard.css',
    'DHT/static/js/dashboard.js'
]
for f in files:
    if os.path.exists(f):
        print(f'✅ {f}')
    else:
        print(f'❌ {f} MANQUANT')
"
```

---

## 📊 Taille Approximative des Fichiers

- **Code Python :** ~50-100 KB
- **Templates HTML :** ~30-50 KB
- **CSS/JS :** ~20-30 KB
- **Base de données :** Variable (dépend des données)
- **Documentation :** ~50-100 KB

**Total estimé :** ~200-300 KB (sans la base de données et venv)

---

## 🚀 Pour Démarrer le Projet

### Fichiers minimum requis :
1. ✅ Tous les fichiers dans `projet/`
2. ✅ Tous les fichiers dans `DHT/` (sauf tests.py)
3. ✅ Tous les templates dans `templates/`
4. ✅ Fichiers statiques dans `DHT/static/`
5. ✅ `manage.py` et `requirement.txt`

### Commandes de démarrage :
```bash
# 1. Installer les dépendances
pip install -r requirement.txt

# 2. Appliquer les migrations
python manage.py migrate

# 3. Créer un superutilisateur
python create_superuser.py

# 4. Créer les opérateurs
python creer_operateurs.py

# 5. Lancer le serveur
python manage.py runserver
```

---

**Note :** Les fichiers marqués ⚠️ CRITIQUE sont absolument nécessaires pour que le projet fonctionne. Les autres fichiers améliorent les fonctionnalités mais ne sont pas strictement requis.


