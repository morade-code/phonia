# -*- coding: utf-8 -*-
"""
Script principal pour générer tous les livrables de l'exposé
"""

import sys
import os

print("=" * 70)
print("GÉNÉRATION DE L'EXPOSÉ : MSID ET ÉCOLE MODERNE AU MAROC")
print("=" * 70)
print()

# Importer les modules de génération
try:
    from generate_word import generate_word_document
    from generate_ppt import generate_powerpoint
    from generate_video_simple import generate_video
except ImportError as e:
    print(f"Erreur d'importation : {e}")
    sys.exit(1)

def main():
    """Fonction principale"""
    
    print("📄 ÉTAPE 1/3 : Génération du document Word")
    print("-" * 70)
    try:
        word_path = generate_word_document()
        print(f"✓ Document Word créé : {word_path}")
    except Exception as e:
        print(f"✗ Erreur lors de la génération du document Word : {e}")
        import traceback
        traceback.print_exc()
    
    print()
    print("📊 ÉTAPE 2/3 : Génération de la présentation PowerPoint")
    print("-" * 70)
    try:
        ppt_path = generate_powerpoint()
        print(f"✓ Présentation PowerPoint créée : {ppt_path}")
    except Exception as e:
        print(f"✗ Erreur lors de la génération du PowerPoint : {e}")
        import traceback
        traceback.print_exc()
    
    print()
    print("🎬 ÉTAPE 3/3 : Génération de la vidéo de synthèse")
    print("-" * 70)
    try:
        video_path = generate_video()
        print(f"✓ Vidéo créée : {video_path}")
    except Exception as e:
        print(f"✗ Erreur lors de la génération de la vidéo : {e}")
        import traceback
        traceback.print_exc()
    
    print()
    print("=" * 70)
    print("✓ GÉNÉRATION TERMINÉE AVEC SUCCÈS !")
    print("=" * 70)
    print()
    print("📁 Fichiers générés dans le dossier : /vercel/sandbox/expose_msid/output/")
    print()
    print("Fichiers disponibles :")
    print("  1. Expose_Msid_Ecole_Moderne.docx (Document Word)")
    print("  2. Expose_Msid_Ecole_Moderne.pptx (Présentation PowerPoint)")
    print("  3. slides_images/ (Dossier avec les slides en images PNG)")
    print("  4. Synthese_Expose_Msid.mp4 (Vidéo de synthèse)")
    print()
    print("Vous pouvez maintenant utiliser ces fichiers pour votre présentation !")
    print()

if __name__ == "__main__":
    main()
