#!/usr/bin/env python3
"""
Script pour télécharger les données et modèles nécessaires au projet.
Ces fichiers sont trop volumineux pour être stockés directement sur GitHub.
"""

import os
import requests
import zipfile
from pathlib import Path

def download_file(url, filename):
    """Télécharge un fichier depuis une URL"""
    print(f"Téléchargement de {filename}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    with open(filename, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"✓ {filename} téléchargé avec succès")

def setup_directories():
    """Crée les répertoires nécessaires"""
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)

def main():
    print("=== Téléchargement des données et modèles ===")
    print("Ce script télécharge les fichiers volumineux nécessaires au projet.")
    print("Ces fichiers ne sont pas inclus dans le dépôt GitHub car ils sont trop volumineux.\n")
    
    setup_directories()
    
    # URLs des fichiers (à remplacer par vos vraies URLs de stockage)
    files_to_download = {
        # Données
        "data/recs2015_public_v4.csv": "https://example.com/recs2015_public_v4.csv",
        "data/codebook_publicv4.xlsx": "https://example.com/codebook_publicv4.xlsx",
        
        # Modèles
        "models/KWH_model.pkl": "https://example.com/KWH_model.pkl",
        "models/NGXBTU_model.pkl": "https://example.com/NGXBTU_model.pkl",
        "models/FOXBTU_model.pkl": "https://example.com/FOXBTU_model.pkl",
        "models/LPXBTU_model.pkl": "https://example.com/LPXBTU_model.pkl",
    }
    
    print("⚠️  ATTENTION: Les URLs dans ce script sont des exemples.")
    print("Vous devez remplacer ces URLs par les vraies URLs de vos fichiers.")
    print("Vous pouvez utiliser des services comme:")
    print("- Google Drive (avec lien de partage)")
    print("- Dropbox")
    print("- OneDrive")
    print("- AWS S3")
    print("- GitHub Releases (pour les modèles)")
    print()
    
    # Vérifier si les fichiers existent déjà
    missing_files = []
    for filepath, url in files_to_download.items():
        if not os.path.exists(filepath):
            missing_files.append((filepath, url))
        else:
            print(f"✓ {filepath} existe déjà")
    
    if not missing_files:
        print("\n🎉 Tous les fichiers sont déjà présents!")
        return
    
    print(f"\nFichiers manquants: {len(missing_files)}")
    for filepath, url in missing_files:
        print(f"- {filepath}")
    
    print("\nPour télécharger les fichiers, modifiez ce script avec les vraies URLs.")
    print("Puis exécutez: python download_data.py")

if __name__ == "__main__":
    main()
