#!/usr/bin/env python
"""
Script pour créer un superutilisateur Django
Usage: python create_superuser.py [username] [email] [password]
Ou sans arguments pour utiliser les valeurs par défaut (admin/admin@example.com/admin123)
"""
import os
import sys
import django

# Configuration de Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projet.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def create_superuser(username=None, email=None, password=None):
    # Valeurs par défaut pour le développement
    if not username:
        username = 'admin'
    if not email:
        email = 'admin@example.com'
    if not password:
        password = 'admin123'
    
    # Vérifier si l'utilisateur existe déjà
    if User.objects.filter(username=username).exists():
        print(f"[ATTENTION] L'utilisateur '{username}' existe deja!")
        print(f"Suppression de l'ancien utilisateur...")
        User.objects.filter(username=username).delete()
        print(f"Utilisateur '{username}' supprime.")
    
    # Créer le superutilisateur
    try:
        User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )
        print(f"\n[SUCCES] Superutilisateur cree avec succes!")
        print(f"   Username: {username}")
        print(f"   Email: {email}")
        print(f"   Password: {password}")
        print(f"\nVous pouvez maintenant vous connecter a http://127.0.0.1:8000/login/")
    except Exception as e:
        print(f"\n[ERREUR] Erreur lors de la creation: {e}")

if __name__ == '__main__':
    # Accepter les arguments en ligne de commande
    if len(sys.argv) >= 4:
        username = sys.argv[1]
        email = sys.argv[2]
        password = sys.argv[3]
        create_superuser(username, email, password)
    elif len(sys.argv) == 2:
        # Juste le username, utiliser les valeurs par défaut pour le reste
        create_superuser(username=sys.argv[1])
    else:
        # Aucun argument, utiliser les valeurs par défaut
        print("Creation d'un superutilisateur avec les valeurs par defaut:")
        print("  Username: admin")
        print("  Email: admin@example.com")
        print("  Password: admin123")
        print("\n(Pour personnaliser, utilisez: python create_superuser.py username email password)\n")
        create_superuser()

