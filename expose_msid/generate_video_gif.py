# -*- coding: utf-8 -*-
"""
Générateur de GIF animé pour l'exposé (alternative à la vidéo MP4)
"""

from PIL import Image, ImageDraw, ImageFont
import os
from content import CONTENT

def create_text_image(text, size=(1920, 1080), bg_color=(255, 255, 255), 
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
    
    return img

def create_title_image(title, subtitle):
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
    
    return img

def generate_animated_gif():
    """Génère un GIF animé de synthèse de l'exposé"""
    
    print("Génération du GIF animé de synthèse...")
    
    frames = []
    durations_ms = []
    
    # === FRAME 1 : TITRE ===
    print("  Création du frame titre...")
    frame1 = create_title_image(
        "Le Msid et l'École Moderne",
        "Synthèse de l'exposé"
    )
    frames.append(frame1)
    durations_ms.append(5000)  # 5 secondes
    
    # === FRAME 2 : INTRODUCTION ===
    print("  Création du frame introduction...")
    intro_text = """Le Maroc possède une riche tradition éducative.
Le Msid a été le pilier de l'éducation pendant des siècles.
L'école moderne répond aux besoins contemporains.
Comment ces deux systèmes peuvent-ils coexister ?"""
    
    frame2 = create_text_image(intro_text, bg_color=(240, 248, 255))
    frames.append(frame2)
    durations_ms.append(6000)  # 6 secondes
    
    # === FRAME 3 : LE MSID TITRE ===
    print("  Création du frame Msid titre...")
    frame3 = create_title_image("Le Msid", "École Traditionnelle Coranique")
    frames.append(frame3)
    durations_ms.append(3000)  # 3 secondes
    
    # === FRAME 4 : LE MSID CONTENU ===
    print("  Création du frame Msid contenu...")
    msid_text = """Le Msid est une école coranique traditionnelle.
Apprentissage du Coran et de la langue arabe.
Le Fqih enseigne avec la méthode de mémorisation.
Transmission des valeurs islamiques et culturelles.
Rôle social important dans la communauté."""
    
    frame4 = create_text_image(msid_text, bg_color=(240, 248, 255))
    frames.append(frame4)
    durations_ms.append(7000)  # 7 secondes
    
    # === FRAME 5 : ÉCOLE MODERNE TITRE ===
    print("  Création du frame école moderne titre...")
    frame5 = create_title_image("L'École Moderne", "")
    frames.append(frame5)
    durations_ms.append(3000)  # 3 secondes
    
    # === FRAME 6 : ÉCOLE MODERNE CONTENU ===
    print("  Création du frame école moderne contenu...")
    modern_text = """Système éducatif développé après l'indépendance.
Programmes diversifiés : sciences, langues, arts.
Méthodes pédagogiques modernes et participatives.
Préparation aux défis du XXIe siècle.
Formation de citoyens compétents et responsables."""
    
    frame6 = create_text_image(modern_text, bg_color=(245, 255, 250))
    frames.append(frame6)
    durations_ms.append(7000)  # 7 secondes
    
    # === FRAME 7 : COMPLÉMENTARITÉ TITRE ===
    print("  Création du frame complémentarité titre...")
    frame7 = create_title_image("Complémentarité", "Tradition et Modernité")
    frames.append(frame7)
    durations_ms.append(3000)  # 3 secondes
    
    # === FRAME 8 : COMPLÉMENTARITÉ CONTENU ===
    print("  Création du frame complémentarité contenu...")
    complement_text = """Les deux systèmes ne sont pas contradictoires.
Le Msid préserve l'identité culturelle et religieuse.
L'école moderne apporte les compétences nécessaires.
Ensemble, ils forment des citoyens équilibrés.
L'avenir : équilibre entre tradition et innovation."""
    
    frame8 = create_text_image(complement_text, bg_color=(255, 250, 240))
    frames.append(frame8)
    durations_ms.append(8000)  # 8 secondes
    
    # === FRAME 9 : CONCLUSION ===
    print("  Création du frame conclusion...")
    conclusion_text = """Le Msid : patrimoine éducatif précieux.
L'école moderne : indispensable pour l'avenir.
Préserver notre richesse tout en innovant.
Construire des ponts entre tradition et modernité.
من جهل أصله، ضاع مستقبله"""
    
    frame9 = create_text_image(conclusion_text, bg_color=(255, 255, 255), text_color=(0, 51, 102))
    frames.append(frame9)
    durations_ms.append(8000)  # 8 secondes
    
    # === FRAME 10 : FIN ===
    print("  Création du frame final...")
    frame10 = create_title_image("Merci !", "والسلام عليكم ورحمة الله وبركاته")
    frames.append(frame10)
    durations_ms.append(4000)  # 4 secondes
    
    # === SAUVEGARDE DU GIF ===
    print("\nCréation du GIF animé...")
    output_path = '/vercel/sandbox/expose_msid/output/Synthese_Expose_Msid.gif'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Sauvegarder le GIF avec les durées spécifiées
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=durations_ms,
        loop=0,  # Boucle infinie
        optimize=False
    )
    
    print(f"\n✓ GIF animé créé avec succès : {output_path}")
    
    # Calculer la durée totale
    total_duration = sum(durations_ms) / 1000
    print(f"  Durée totale : {total_duration:.1f} secondes")
    print(f"  Nombre de frames : {len(frames)}")
    
    # Sauvegarder aussi les frames individuels
    frames_dir = '/vercel/sandbox/expose_msid/output/video_frames'
    os.makedirs(frames_dir, exist_ok=True)
    
    for idx, frame in enumerate(frames, 1):
        frame_path = f"{frames_dir}/frame_{idx:02d}.png"
        frame.save(frame_path)
    
    print(f"  Frames individuels sauvegardés dans : {frames_dir}")
    
    return output_path

if __name__ == "__main__":
    generate_animated_gif()
