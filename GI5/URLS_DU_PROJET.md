# 📍 Liste complète des URLs du Projet Amine

## 🌐 URL de base
**Serveur Django :** `http://127.0.0.1:8000/` ou `http://localhost:8000/`

---

## 📋 Pages principales (Interface utilisateur)

### 1. Dashboard principal
- **URL :** `http://127.0.0.1:8000/`
- **Nom Django :** `dashboard`
- **Description :** Page d'accueil avec les cartes de température, humidité et incidents
- **Accès :** Public (mais certaines fonctionnalités nécessitent une connexion)

### 2. Page de connexion
- **URL :** `http://127.0.0.1:8000/login/`
- **Nom Django :** `login`
- **Description :** Page de connexion pour les administrateurs et opérateurs
- **Accès :** Public

### 3. Déconnexion
- **URL :** `http://127.0.0.1:8000/logout/`
- **Nom Django :** `logout`
- **Description :** Déconnexion de l'utilisateur
- **Accès :** Authentifié

---

## 📊 Graphiques et visualisations

### 4. Graphique historique température
- **URL :** `http://127.0.0.1:8000/graph_temp/`
- **Nom Django :** `graph_temp`
- **Description :** Graphique interactif de l'historique des températures
- **Accès :** Public

### 5. Graphique historique humidité
- **URL :** `http://127.0.0.1:8000/graph_hum/`
- **Nom Django :** `graph_hum`
- **Description :** Graphique interactif de l'historique de l'humidité
- **Accès :** Public

---

## 🚨 Gestion des incidents

### 6. Archives des incidents
- **URL :** `http://127.0.0.1:8000/incidents/`
- **Nom Django :** `incidents`
- **Description :** Page d'archives de tous les incidents (tableau)
- **Accès :** Public

### 7. Liste des incidents (pour opérateurs)
- **URL :** `http://127.0.0.1:8000/gestion-incidents/`
- **Nom Django :** `liste_incidents`
- **Description :** Interface de gestion des incidents pour les opérateurs
- **Accès :** Authentifié (recommandé pour opérateurs)

### 8. Détail d'un incident
- **URL :** `http://127.0.0.1:8000/gestion-incidents/<incident_id>/`
- **Exemple :** `http://127.0.0.1:8000/gestion-incidents/1/`
- **Nom Django :** `detail_incident`
- **Description :** Page de détail d'un incident spécifique
- **Accès :** Authentifié

### 9. Accuser réception d'un incident
- **URL :** `http://127.0.0.1:8000/gestion-incidents/<incident_id>/accuser-reception/`
- **Exemple :** `http://127.0.0.1:8000/gestion-incidents/1/accuser-reception/`
- **Nom Django :** `accuser_reception_incident`
- **Description :** Action pour accuser réception d'un incident
- **Accès :** Authentifié (opérateur assigné)

### 10. Commenter un incident
- **URL :** `http://127.0.0.1:8000/gestion-incidents/<incident_id>/commenter/`
- **Exemple :** `http://127.0.0.1:8000/gestion-incidents/1/commenter/`
- **Nom Django :** `ajouter_commentaire_incident`
- **Description :** Action pour ajouter un commentaire à un incident
- **Accès :** Authentifié (opérateur assigné)

### 11. Résoudre un incident
- **URL :** `http://127.0.0.1:8000/gestion-incidents/<incident_id>/resoudre/`
- **Exemple :** `http://127.0.0.1:8000/gestion-incidents/1/resoudre/`
- **Nom Django :** `resoudre_incident`
- **Description :** Action pour marquer un incident comme résolu
- **Accès :** Authentifié (opérateur assigné)

### 12. Traiter un incident
- **URL :** `http://127.0.0.1:8000/gestion-incidents/<incident_id>/traiter/`
- **Exemple :** `http://127.0.0.1:8000/gestion-incidents/1/traiter/`
- **Nom Django :** `traiter_incident`
- **Description :** Action pour traiter un incident
- **Accès :** Authentifié (opérateur assigné)

---

## 🔌 API REST (JSON)

### 13. Liste des données (GET)
- **URL :** `http://127.0.0.1:8000/api/`
- **Nom Django :** `json`
- **Méthode :** GET
- **Description :** Récupère toutes les données du capteur DHT11
- **Paramètres optionnels :** 
  - `?start=YYYY-MM-DD` (date de début)
  - `?end=YYYY-MM-DD` (date de fin)
- **Exemple :** `http://127.0.0.1:8000/api/?start=2024-01-01&end=2024-12-31`
- **Accès :** Public

### 14. Envoyer des données (POST)
- **URL :** `http://127.0.0.1:8000/api/post/`
- **Nom Django :** `json`
- **Méthode :** POST
- **Description :** Envoie de nouvelles données de température et humidité
- **Body JSON :** 
  ```json
  {
    "temp": 25.5,
    "hum": 60.0
  }
  ```
- **Accès :** Public

### 15. Dernière mesure (GET)
- **URL :** `http://127.0.0.1:8000/latest/`
- **Nom Django :** `latest_json`
- **Méthode :** GET
- **Description :** Récupère la dernière mesure avec le temps écoulé
- **Accès :** Public

---

## 🔐 Interface d'administration Django

### 16. Interface Admin Django
- **URL :** `http://127.0.0.1:8000/admin/`
- **Description :** Interface d'administration Django complète
- **Accès :** Authentifié (superutilisateur ou staff)

**Sections disponibles dans l'admin :**
- **Auth** → **Users** : Gestion des utilisateurs
- **Auth** → **Groups** : Gestion des groupes
- **DHT** → **Dht11s** : Gestion des données du capteur
- **DHT** → **Operateurs** : Gestion des opérateurs
- **DHT** → **Incidents** : Gestion des incidents

### 17. Graphiques dans l'admin
- **URL :** `http://127.0.0.1:8000/admin/DHT/dht11/graphs/`
- **Description :** Graphiques des données DHT11 dans l'interface admin
- **Accès :** Authentifié (staff)

---

## 📝 Résumé rapide

### Pages principales
- `/` - Dashboard
- `/login/` - Connexion
- `/logout/` - Déconnexion
- `/graph_temp/` - Graphique température
- `/graph_hum/` - Graphique humidité
- `/incidents/` - Archives incidents

### Gestion incidents
- `/gestion-incidents/` - Liste incidents
- `/gestion-incidents/<id>/` - Détail incident
- `/gestion-incidents/<id>/accuser-reception/` - Accuser réception
- `/gestion-incidents/<id>/commenter/` - Commenter
- `/gestion-incidents/<id>/resoudre/` - Résoudre
- `/gestion-incidents/<id>/traiter/` - Traiter

### API
- `/api/` - GET : Liste des données
- `/api/post/` - POST : Envoyer des données
- `/latest/` - GET : Dernière mesure

### Admin
- `/admin/` - Interface admin Django

---

## 🔑 Identifiants de connexion

### Administrateurs
- **Username:** `admin` | **Password:** `admin123`
- **Username:** `amine_admin` | **Password:** `amine123`

### Opérateurs
- **Username:** `amine_operateur1` | **Password:** `amine123`
- **Username:** `amine_operateur2` | **Password:** `amine123`
- **Username:** `amine_operateur3` | **Password:** `amine123`

---

## 🚀 Démarrage du serveur

Pour démarrer le serveur :
```bash
cd GI5
.\venv\Scripts\Activate.ps1
python manage.py runserver
```

Le serveur sera accessible à : **http://127.0.0.1:8000/**


