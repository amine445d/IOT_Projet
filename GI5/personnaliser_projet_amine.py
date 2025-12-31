#!/usr/bin/env python
"""
Script pour personnaliser le projet avec le nom 'amine'
- Supprime tous les utilisateurs et opérateurs existants
- Crée de nouveaux opérateurs et utilisateurs avec le nom 'amine'
"""
import os
import sys
import django

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projet.settings')
django.setup()

from django.contrib.auth.models import User
from DHT.models import Operateur, Incident

print("=" * 70)
print("PERSONNALISATION DU PROJET POUR AMINE")
print("=" * 70)

# Étape 1: Supprimer tous les opérateurs et leurs liens
print("\n[ETAPE 1] Suppression des operateurs existants...")
operateurs_existants = Operateur.objects.all()
count_operateurs = operateurs_existants.count()
for op in operateurs_existants:
    print(f"  - Suppression: {op.nom} (ordre {op.ordre_escalade})")
    op.delete()
print(f"[OK] {count_operateurs} operateurs supprimes")

# Étape 2: Supprimer tous les utilisateurs (sauf le superutilisateur admin)
print("\n[ETAPE 2] Suppression des utilisateurs existants (sauf admin)...")
users_existants = User.objects.exclude(username='admin')
count_users = users_existants.count()
for user in users_existants:
    print(f"  - Suppression: {user.username} ({user.email})")
    user.delete()
print(f"[OK] {count_users} utilisateurs supprimes")

# Étape 3: Créer les nouveaux opérateurs avec le nom 'amine'
print("\n[ETAPE 3] Creation des nouveaux operateurs avec le nom 'amine'...")
operateurs_data = [
    {
        'nom': 'Amine Operateur 1',
        'email': 'amine.operateur1@example.com',
        'telephone': '+33123456780',
        'ordre_escalade': 1,
        'actif': True
    },
    {
        'nom': 'Amine Operateur 2',
        'email': 'amine.operateur2@example.com',
        'telephone': '+33123456781',
        'ordre_escalade': 2,
        'actif': True
    },
    {
        'nom': 'Amine Operateur 3',
        'email': 'amine.operateur3@example.com',
        'telephone': '+33123456782',
        'ordre_escalade': 3,
        'actif': True
    },
]

for op_data in operateurs_data:
    op = Operateur.objects.create(**op_data)
    print(f"  [OK] Operateur {op.ordre_escalade} cree: {op.nom} ({op.email})")

# Étape 4: Créer les utilisateurs Django pour chaque opérateur
print("\n[ETAPE 4] Creation des utilisateurs Django pour les operateurs...")
for op in Operateur.objects.all().order_by('ordre_escalade'):
    username = f"amine_operateur{op.ordre_escalade}"
    
    user = User.objects.create_user(
        username=username,
        email=op.email,
        password='amine123',  # Mot de passe par défaut
        first_name='Amine',
        last_name=f'Operateur {op.ordre_escalade}',
        is_staff=False,
        is_active=True
    )
    
    # Lier l'opérateur à l'utilisateur
    op.user = user
    op.save()
    
    print(f"  [OK] Utilisateur cree: {username} (mot de passe: amine123)")
    print(f"       Lie a l'operateur: {op.nom}")

# Étape 5: Créer un utilisateur admin supplémentaire pour Amine
print("\n[ETAPE 5] Creation d'un utilisateur admin pour Amine...")
if not User.objects.filter(username='amine_admin').exists():
    amine_admin = User.objects.create_superuser(
        username='amine_admin',
        email='amine.admin@example.com',
        password='amine123',
        first_name='Amine',
        last_name='Admin',
        is_staff=True,
        is_superuser=True
    )
    print(f"  [OK] Superutilisateur cree: amine_admin (mot de passe: amine123)")
else:
    print(f"  [EXISTANT] L'utilisateur amine_admin existe deja")

print("\n" + "=" * 70)
print("PERSONNALISATION TERMINEE AVEC SUCCES!")
print("=" * 70)
print("\n[RESUME]")
print("  - Tous les anciens operateurs et utilisateurs ont ete supprimes")
print("  - 3 nouveaux operateurs crees avec le nom 'amine'")
print("  - 3 nouveaux utilisateurs crees (amine_operateur1, amine_operateur2, amine_operateur3)")
print("  - 1 superutilisateur cree (amine_admin)")
print("\n[IDENTIFIANTS]")
print("  Admin principal:")
print("    Username: admin")
print("    Password: admin123")
print("\n  Admin Amine:")
print("    Username: amine_admin")
print("    Password: amine123")
print("\n  Operateurs:")
print("    Username: amine_operateur1, amine_operateur2, amine_operateur3")
print("    Password: amine123 (pour tous)")
print("\n[IMPORTANT]")
print("  - Modifiez les emails dans l'interface admin Django pour utiliser vos vrais emails")
print("  - Changez les mots de passe apres la premiere connexion")
print("=" * 70)


