# -*- coding: utf-8 -*-
"""
Générateur de vidéo de synthèse pour l'exposé
"""

try:
    from moviepy.editor import ImageClip, concatenate_videoclips
except ImportError:
    try:
        from moviepy import ImageClip, concatenate_videoclips
    except ImportError:
        print("Erreur : moviepy n'est pas correctement installé")
        import sys
        sys.exit(1)

from PIL import Image, ImageDraw, ImageFont
import os
from content import CONTENT

def create_text_clip(text, duration, size=(1920, 1080), bg_color=(255, 255, 255), 
                     text_color=(0, 0, 0), font_size=60):
    """Crée un clip vidéo avec du texte"""
    
    # Créer une image avec le texte
    img = Image.new('RGB', size, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Charger une police
    try:
        font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", font_size)
        small_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", font_size - 20)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Diviser le texte en lignes pour qu'il tienne dans l'image
    words = text.split()
    lines = []
    current_line = ""
    
    for word in words:
        test_line = current_line + " " + word if current_line else word
        bbox = draw.textbbox((0, 0), test_line, font=small_font)
        if bbox[2] - bbox[0] < size[0] - 200:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    
    if current_line:
        lines.append(current_line)
    
    # Limiter le nombre de lignes
    if len(lines) > 12:
        lines = lines[:12]
    
    # Calculer la position de départ pour centrer verticalement
    line_height = 80
    total_height = len(lines) * line_height
    start_y = (size[1] - total_height) // 2
    
    # Dessiner chaque ligne
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=small_font)
        text_width = bbox[2] - bbox[0]
        x = (size[0] - text_width) // 2
        y = start_y + i * line_height
        draw.text((x, y), line, fill=text_color, font=small_font)
    
    # Sauvegarder l'image temporairement
    temp_img_path = f'/tmp/temp_clip_{hash(text)}.png'
    img.save(temp_img_path)
    
    # Créer le clip
    clip = ImageClip(temp_img_path).set_duration(duration)
    
    return clip

def create_title_clip(title, subtitle, duration):
    """Crée un clip de titre"""
    img = Image.new('RGB', (1920, 1080), color=(0, 51, 102))
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 80)
        subtitle_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 40)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    # Titre
    bbox = draw.textbbox((0, 0), title, font=title_font)
    text_width = bbox[2] - bbox[0]
    x = (1920 - text_width) // 2
    
    # Diviser le titre si trop long
    if text_width > 1800:
        words = title.split()
        mid = len(words) // 2
        line1 = " ".join(words[:mid])
        line2 = " ".join(words[mid:])
        
        bbox1 = draw.textbbox((0, 0), line1, font=title_font)
        bbox2 = draw.textbbox((0, 0), line2, font=title_font)
        
        x1 = (1920 - (bbox1[2] - bbox1[0])) // 2
        x2 = (1920 - (bbox2[2] - bbox2[0])) // 2
        
        draw.text((x1, 350), line1, fill=(255, 255, 255), font=title_font)
        draw.text((x2, 450), line2, fill=(255, 255, 255), font=title_font)
    else:
        draw.text((x, 400), title, fill=(255, 255, 255), font=title_font)
    
    # Sous-titre
    if subtitle:
        bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        text_width = bbox[2] - bbox[0]
        x = (1920 - text_width) // 2
        draw.text((x, 600), subtitle, fill=(200, 200, 200), font=subtitle_font)
    
    temp_img_path = f'/tmp/temp_title_{hash(title)}.png'
    img.save(temp_img_path)
    
    clip = ImageClip(temp_img_path).set_duration(duration)
    return clip

def generate_video():
    """Génère la vidéo de synthèse de l'exposé"""
    
    print("Génération de la vidéo de synthèse...")
    
    clips = []
    
    # === CLIP 1 : TITRE ===
    print("  Création du clip titre...")
    title_clip = create_title_clip(
        "Le Msid et l'École Moderne",
        "Synthèse de l'exposé",
        5
    )
    clips.append(title_clip)
    
    # === CLIP 2 : INTRODUCTION ===
    print("  Création du clip introduction...")
    intro_text = """Le Maroc possède une riche tradition éducative.
Le Msid a été le pilier de l'éducation pendant des siècles.
L'école moderne répond aux besoins contemporains.
Comment ces deux systèmes peuvent-ils coexister ?"""
    
    intro_clip = create_text_clip(intro_text, 6, bg_color=(240, 248, 255))
    clips.append(intro_clip)
    
    # === CLIP 3 : LE MSID ===
    print("  Création du clip Msid...")
    msid_title = create_title_clip("Le Msid", "École Traditionnelle Coranique", 3)
    clips.append(msid_title)
    
    msid_text = """Le Msid est une école coranique traditionnelle.
Apprentissage du Coran et de la langue arabe.
Le Fqih enseigne avec la méthode de mémorisation.
Transmission des valeurs islamiques et culturelles.
Rôle social important dans la communauté."""
    
    msid_clip = create_text_clip(msid_text, 7, bg_color=(240, 248, 255))
    clips.append(msid_clip)
    
    # === CLIP 4 : L'ÉCOLE MODERNE ===
    print("  Création du clip école moderne...")
    modern_title = create_title_clip("L'École Moderne", "", 3)
    clips.append(modern_title)
    
    modern_text = """Système éducatif développé après l'indépendance.
Programmes diversifiés : sciences, langues, arts.
Méthodes pédagogiques modernes et participatives.
Préparation aux défis du XXIe siècle.
Formation de citoyens compétents et responsables."""
    
    modern_clip = create_text_clip(modern_text, 7, bg_color=(245, 255, 250))
    clips.append(modern_clip)
    
    # === CLIP 5 : COMPLÉMENTARITÉ ===
    print("  Création du clip complémentarité...")
    complement_title = create_title_clip("Complémentarité", "Tradition et Modernité", 3)
    clips.append(complement_title)
    
    complement_text = """Les deux systèmes ne sont pas contradictoires.
Le Msid préserve l'identité culturelle et religieuse.
L'école moderne apporte les compétences nécessaires.
Ensemble, ils forment des citoyens équilibrés.
L'avenir : équilibre entre tradition et innovation."""
    
    complement_clip = create_text_clip(complement_text, 8, bg_color=(255, 250, 240))
    clips.append(complement_clip)
    
    # === CLIP 6 : CONCLUSION ===
    print("  Création du clip conclusion...")
    conclusion_text = """Le Msid : patrimoine éducatif précieux.
L'école moderne : indispensable pour l'avenir.
Préserver notre richesse tout en innovant.
Construire des ponts entre tradition et modernité.
من جهل أصله، ضاع مستقبله"""
    
    conclusion_clip = create_text_clip(conclusion_text, 8, bg_color=(255, 255, 255), 
                                      text_color=(0, 51, 102))
    clips.append(conclusion_clip)
    
    # === CLIP 7 : FIN ===
    print("  Création du clip final...")
    end_clip = create_title_clip("Merci !", "والسلام عليكم ورحمة الله وبركاته", 4)
    clips.append(end_clip)
    
    # === ASSEMBLAGE ===
    print("\nAssemblage de la vidéo...")
    final_video = concatenate_videoclips(clips, method="compose")
    
    # === SAUVEGARDE ===
    output_path = '/vercel/sandbox/expose_msid/output/Synthese_Expose_Msid.mp4'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print("Écriture du fichier vidéo (cela peut prendre quelques minutes)...")
    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        audio=False,
        preset='ultrafast',
        threads=4
    )
    
    print(f"\n✓ Vidéo créée avec succès : {output_path}")
    print(f"  Durée totale : {final_video.duration:.1f} secondes")
    
    # Nettoyer les fichiers temporaires
    for clip in clips:
        clip.close()
    
    return output_path

if __name__ == "__main__":
    generate_video()
