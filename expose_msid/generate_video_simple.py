# -*- coding: utf-8 -*-
"""
Générateur de vidéo de synthèse pour l'exposé (version simplifiée avec ffmpeg)
"""

from PIL import Image, ImageDraw, ImageFont
import os
import subprocess
from content import CONTENT

def create_text_image(text, filename, size=(1920, 1080), bg_color=(255, 255, 255), 
                      text_color=(0, 0, 0), font_size=50):
    """Crée une image avec du texte"""
    
    img = Image.new('RGB', size, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Charger une police
    try:
        font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", font_size)
        small_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", font_size - 10)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Diviser le texte en lignes
    lines = text.strip().split('\n')
    
    # Calculer la position de départ pour centrer verticalement
    line_height = 70
    total_height = len(lines) * line_height
    start_y = (size[1] - total_height) // 2
    
    # Dessiner chaque ligne
    for i, line in enumerate(lines):
        if line.strip():
            bbox = draw.textbbox((0, 0), line, font=small_font)
            text_width = bbox[2] - bbox[0]
            x = (size[0] - text_width) // 2
            y = start_y + i * line_height
            draw.text((x, y), line, fill=text_color, font=small_font)
    
    img.save(filename)
    return filename

def create_title_image(title, subtitle, filename):
    """Crée une image de titre"""
    img = Image.new('RGB', (1920, 1080), color=(0, 51, 102))
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 70)
        subtitle_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 40)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    # Titre - gérer les titres longs
    words = title.split()
    if len(words) > 5:
        mid = len(words) // 2
        line1 = " ".join(words[:mid])
        line2 = " ".join(words[mid:])
        
        bbox1 = draw.textbbox((0, 0), line1, font=title_font)
        bbox2 = draw.textbbox((0, 0), line2, font=title_font)
        
        x1 = (1920 - (bbox1[2] - bbox1[0])) // 2
        x2 = (1920 - (bbox2[2] - bbox2[0])) // 2
        
        draw.text((x1, 400), line1, fill=(255, 255, 255), font=title_font)
        draw.text((x2, 500), line2, fill=(255, 255, 255), font=title_font)
    else:
        bbox = draw.textbbox((0, 0), title, font=title_font)
        text_width = bbox[2] - bbox[0]
        x = (1920 - text_width) // 2
        draw.text((x, 450), title, fill=(255, 255, 255), font=title_font)
    
    # Sous-titre
    if subtitle:
        bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        text_width = bbox[2] - bbox[0]
        x = (1920 - text_width) // 2
        draw.text((x, 600), subtitle, fill=(200, 200, 200), font=subtitle_font)
    
    img.save(filename)
    return filename

def generate_video():
    """Génère la vidéo de synthèse de l'exposé"""
    
    print("Génération de la vidéo de synthèse...")
    
    # Créer le dossier temporaire pour les images
    temp_dir = '/vercel/sandbox/expose_msid/temp_video'
    os.makedirs(temp_dir, exist_ok=True)
    
    images = []
    durations = []
    
    # === IMAGE 1 : TITRE ===
    print("  Création de l'image titre...")
    img1 = create_title_image(
        "Le Msid et l'École Moderne",
        "Synthèse de l'exposé",
        f"{temp_dir}/img_01.png"
    )
    images.append(img1)
    durations.append(5)
    
    # === IMAGE 2 : INTRODUCTION ===
    print("  Création de l'image introduction...")
    intro_text = """Le Maroc possède une riche tradition éducative.
Le Msid a été le pilier de l'éducation pendant des siècles.
L'école moderne répond aux besoins contemporains.
Comment ces deux systèmes peuvent-ils coexister ?"""
    
    img2 = create_text_image(intro_text, f"{temp_dir}/img_02.png", bg_color=(240, 248, 255))
    images.append(img2)
    durations.append(6)
    
    # === IMAGE 3 : LE MSID TITRE ===
    print("  Création de l'image Msid titre...")
    img3 = create_title_image("Le Msid", "École Traditionnelle Coranique", f"{temp_dir}/img_03.png")
    images.append(img3)
    durations.append(3)
    
    # === IMAGE 4 : LE MSID CONTENU ===
    print("  Création de l'image Msid contenu...")
    msid_text = """Le Msid est une école coranique traditionnelle.
Apprentissage du Coran et de la langue arabe.
Le Fqih enseigne avec la méthode de mémorisation.
Transmission des valeurs islamiques et culturelles.
Rôle social important dans la communauté."""
    
    img4 = create_text_image(msid_text, f"{temp_dir}/img_04.png", bg_color=(240, 248, 255))
    images.append(img4)
    durations.append(7)
    
    # === IMAGE 5 : ÉCOLE MODERNE TITRE ===
    print("  Création de l'image école moderne titre...")
    img5 = create_title_image("L'École Moderne", "", f"{temp_dir}/img_05.png")
    images.append(img5)
    durations.append(3)
    
    # === IMAGE 6 : ÉCOLE MODERNE CONTENU ===
    print("  Création de l'image école moderne contenu...")
    modern_text = """Système éducatif développé après l'indépendance.
Programmes diversifiés : sciences, langues, arts.
Méthodes pédagogiques modernes et participatives.
Préparation aux défis du XXIe siècle.
Formation de citoyens compétents et responsables."""
    
    img6 = create_text_image(modern_text, f"{temp_dir}/img_06.png", bg_color=(245, 255, 250))
    images.append(img6)
    durations.append(7)
    
    # === IMAGE 7 : COMPLÉMENTARITÉ TITRE ===
    print("  Création de l'image complémentarité titre...")
    img7 = create_title_image("Complémentarité", "Tradition et Modernité", f"{temp_dir}/img_07.png")
    images.append(img7)
    durations.append(3)
    
    # === IMAGE 8 : COMPLÉMENTARITÉ CONTENU ===
    print("  Création de l'image complémentarité contenu...")
    complement_text = """Les deux systèmes ne sont pas contradictoires.
Le Msid préserve l'identité culturelle et religieuse.
L'école moderne apporte les compétences nécessaires.
Ensemble, ils forment des citoyens équilibrés.
L'avenir : équilibre entre tradition et innovation."""
    
    img8 = create_text_image(complement_text, f"{temp_dir}/img_08.png", bg_color=(255, 250, 240))
    images.append(img8)
    durations.append(8)
    
    # === IMAGE 9 : CONCLUSION ===
    print("  Création de l'image conclusion...")
    conclusion_text = """Le Msid : patrimoine éducatif précieux.
L'école moderne : indispensable pour l'avenir.
Préserver notre richesse tout en innovant.
Construire des ponts entre tradition et modernité.
من جهل أصله، ضاع مستقبله"""
    
    img9 = create_text_image(conclusion_text, f"{temp_dir}/img_09.png", 
                            bg_color=(255, 255, 255), text_color=(0, 51, 102))
    images.append(img9)
    durations.append(8)
    
    # === IMAGE 10 : FIN ===
    print("  Création de l'image finale...")
    img10 = create_title_image("Merci !", "والسلام عليكم ورحمة الله وبركاته", f"{temp_dir}/img_10.png")
    images.append(img10)
    durations.append(4)
    
    # === CRÉATION DE LA VIDÉO AVEC FFMPEG ===
    print("\nCréation de la vidéo avec ffmpeg...")
    
    output_path = '/vercel/sandbox/expose_msid/output/Synthese_Expose_Msid.mp4'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Créer un fichier de concaténation pour ffmpeg
    concat_file = f"{temp_dir}/concat.txt"
    with open(concat_file, 'w') as f:
        for img, duration in zip(images, durations):
            f.write(f"file '{img}'\n")
            f.write(f"duration {duration}\n")
        # Répéter la dernière image
        f.write(f"file '{images[-1]}'\n")
    
    # Commande ffmpeg pour créer la vidéo
    cmd = [
        'ffmpeg', '-y',
        '-f', 'concat',
        '-safe', '0',
        '-i', concat_file,
        '-vf', 'fps=25,format=yuv420p',
        '-c:v', 'libx264',
        '-preset', 'fast',
        output_path
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print(f"\n✓ Vidéo créée avec succès : {output_path}")
            
            # Calculer la durée totale
            total_duration = sum(durations)
            print(f"  Durée totale : {total_duration} secondes")
            
            return output_path
        else:
            print(f"\n✗ Erreur lors de la création de la vidéo")
            print(f"Erreur : {result.stderr}")
            return None
    except subprocess.TimeoutExpired:
        print("\n✗ Timeout lors de la création de la vidéo")
        return None
    except FileNotFoundError:
        print("\n✗ ffmpeg n'est pas installé sur le système")
        print("  Les images ont été créées dans : " + temp_dir)
        return None

if __name__ == "__main__":
    generate_video()
