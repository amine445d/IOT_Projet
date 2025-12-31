# Personnalisation du Projet pour Amine

Ce document résume toutes les personnalisations effectuées sur le projet.

## Modifications effectuées

### 1. Utilisateurs et Opérateurs

✅ **Anciens utilisateurs et opérateurs supprimés**
- Tous les opérateurs précédents ont été supprimés
- Tous les utilisateurs (sauf admin) ont été supprimés

✅ **Nouveaux opérateurs créés avec le nom "Amine"**
- **Amine Operateur 1** (ordre d'escalade 1)
- **Amine Operateur 2** (ordre d'escalade 2)
- **Amine Operateur 3** (ordre d'escalade 3)

✅ **Nouveaux utilisateurs créés**
- `amine_operateur1` - Mot de passe: `amine123`
- `amine_operateur2` - Mot de passe: `amine123`
- `amine_operateur3` - Mot de passe: `amine123`
- `amine_admin` - Superutilisateur - Mot de passe: `amine123`

### 2. Templates personnalisés

✅ **Tous les templates ont été mis à jour avec "Projet Amine"**
- `Dashboard.html` - Titre: "Dashboard Température & Humidité (DHT11) - Projet Amine"
- `login.html` - Titre: "Connexion - Dashboard DHT11 - Amine"
- `incidents.html` - Titre: "Archives des incidents (DHT11) - Projet Amine"
- `graph_temp.html` - Titre: "Historique Température - Projet Amine"
- `graph_hum.html` - Titre: "Historique Humidité - Projet Amine"
- `gestion_incidents/liste.html` - Titre: "Gestion des Incidents - DHT11 - Projet Amine"

### 3. Scripts personnalisés

✅ **Scripts mis à jour pour utiliser "amine"**
- `creer_operateurs.py` - Crée maintenant des opérateurs avec le nom "Amine"
- `lier_operateurs_users.py` - Crée des utilisateurs avec le préfixe "amine_"
- `personnaliser_projet_amine.py` - Script de personnalisation complet

## Identifiants de connexion

### Administrateurs
- **Username:** `admin` | **Password:** `admin123`
- **Username:** `amine_admin` | **Password:** `amine123`

### Opérateurs
- **Username:** `amine_operateur1` | **Password:** `amine123`
- **Username:** `amine_operateur2` | **Password:** `amine123`
- **Username:** `amine_operateur3` | **Password:** `amine123`

## Prochaines étapes recommandées

1. **Modifier les emails** dans l'interface admin Django pour utiliser vos vrais emails
2. **Changer les mots de passe** après la première connexion
3. **Tester toutes les fonctionnalités** avec les nouveaux utilisateurs
4. **Personnaliser davantage** selon vos besoins (couleurs, logos, etc.)

## Fichiers modifiés

- `templates/Dashboard.html`
- `templates/login.html`
- `templates/incidents.html`
- `templates/graph_temp.html`
- `templates/graph_hum.html`
- `templates/gestion_incidents/liste.html`
- `creer_operateurs.py`
- `lier_operateurs_users.py`
- `personnaliser_projet_amine.py` (nouveau fichier)

## Comment réinitialiser

Si vous voulez réinitialiser la personnalisation, exécutez :
```bash
python personnaliser_projet_amine.py
```

Ce script supprimera tous les utilisateurs et opérateurs existants et recréera ceux d'Amine.


