# -*- coding: utf-8 -*-
"""
Générateur de présentation PowerPoint et export en images
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from PIL import Image, ImageDraw, ImageFont
import os
from content import CONTENT

def create_title_slide(prs, title_text, subtitle_text=""):
    """Crée une diapositive de titre"""
    slide_layout = prs.slide_layouts[0]  # Layout titre
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = title_text
    title.text_frame.paragraphs[0].font.size = Pt(40)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    if subtitle_text:
        subtitle.text = subtitle_text
        subtitle.text_frame.paragraphs[0].font.size = Pt(20)
    
    return slide

def create_content_slide(prs, title_text, content_text):
    """Crée une diapositive de contenu"""
    slide_layout = prs.slide_layouts[1]  # Layout titre et contenu
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    title.text = title_text
    title.text_frame.paragraphs[0].font.size = Pt(32)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 51, 102)
    
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.clear()
    
    # Diviser le contenu en points
    lines = content_text.strip().split('\n')
    for line in lines:
        if line.strip():
            p = text_frame.add_paragraph()
            p.text = line.strip()
            p.level = 0 if not line.startswith('  ') else 1
            p.font.size = Pt(16) if p.level == 0 else Pt(14)
    
    return slide

def export_slides_to_images(pptx_path, output_dir):
    """Exporte les slides PowerPoint en images PNG"""
    from pptx import Presentation
    
    # Créer le répertoire de sortie
    os.makedirs(output_dir, exist_ok=True)
    
    # Charger la présentation
    prs = Presentation(pptx_path)
    
    # Pour chaque slide, créer une image représentative
    for idx, slide in enumerate(prs.slides, 1):
        # Créer une image pour chaque slide
        img = Image.new('RGB', (1920, 1080), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # Essayer de charger une police
        try:
            title_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 60)
            content_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 36)
        except:
            title_font = ImageFont.load_default()
            content_font = ImageFont.load_default()
        
        # Extraire le titre et le contenu
        title_text = ""
        content_lines = []
        
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                if shape.name.startswith("Title"):
                    title_text = shape.text
                else:
                    if shape.text and shape.text != title_text:
                        content_lines.append(shape.text)
        
        # Dessiner le fond avec une bordure
        draw.rectangle([(0, 0), (1920, 200)], fill=(0, 51, 102))
        
        # Dessiner le titre
        if title_text:
            # Centrer le titre
            bbox = draw.textbbox((0, 0), title_text, font=title_font)
            text_width = bbox[2] - bbox[0]
            title_x = (1920 - text_width) // 2
            draw.text((title_x, 60), title_text, fill=(255, 255, 255), font=title_font)
        
        # Dessiner le contenu
        y_position = 280
        for line in content_lines:
            if line.strip():
                # Gérer les lignes longues
                words = line.split()
                current_line = ""
                for word in words:
                    test_line = current_line + " " + word if current_line else word
                    bbox = draw.textbbox((0, 0), test_line, font=content_font)
                    if bbox[2] - bbox[0] < 1700:
                        current_line = test_line
                    else:
                        if current_line:
                            draw.text((100, y_position), current_line, fill=(0, 0, 0), font=content_font)
                            y_position += 50
                        current_line = word
                
                if current_line:
                    draw.text((100, y_position), current_line, fill=(0, 0, 0), font=content_font)
                    y_position += 50
                
                if y_position > 1000:
                    break
        
        # Ajouter le numéro de slide
        footer_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 24) if os.path.exists("/usr/share/fonts/dejavu/DejaVuSans.ttf") else content_font
        draw.text((1800, 1040), f"{idx}", fill=(100, 100, 100), font=footer_font)
        
        # Sauvegarder l'image
        img_path = os.path.join(output_dir, f'slide_{idx:02d}.png')
        img.save(img_path)
        print(f"  ✓ Slide {idx} exportée : {img_path}")
    
    print(f"\n✓ {len(prs.slides)} slides exportées en images dans : {output_dir}")

def generate_powerpoint():
    """Génère la présentation PowerPoint complète"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # === SLIDE 1 : PAGE DE TITRE ===
    create_title_slide(
        prs,
        CONTENT['titre'],
        "Présenté par [Votre Nom] et Achraf\nSous la direction de Mme Fatima Zahrae El Maamoui"
    )
    
    # === SLIDE 2 : REMERCIEMENTS ===
    create_content_slide(
        prs,
        "Remerciements",
        """Madame Fatima Zahrae El Maamoui,
        
Nous vous remercions sincèrement pour la confiance que vous nous avez accordée.

Votre enseignement et votre encouragement nous motivent à donner le meilleur de nous-mêmes."""
    )
    
    # === SLIDE 3 : INTRODUCTION ===
    create_content_slide(
        prs,
        "Introduction",
        """• Le Maroc possède une riche tradition éducative
• Le Msid : pilier historique de l'éducation marocaine
• L'école moderne : réponse aux besoins contemporains
• Question centrale : Comment ces deux systèmes peuvent-ils coexister ?"""
    )
    
    # === SLIDES SUR LE MSID ===
    create_title_slide(prs, "I. Le Msid", "L'École Traditionnelle Coranique")
    
    create_content_slide(
        prs,
        "Définition et Origines du Msid",
        """• École coranique traditionnelle au Maroc
• Apprentissage du Coran et de la langue arabe
• Remonte aux premières dynasties islamiques
• Attaché aux mosquées et financé par les Habous
• Seul système éducatif accessible à la majorité"""
    )
    
    create_content_slide(
        prs,
        "Organisation du Msid",
        """• Le Fqih : enseignant et érudit religieux
• La Louha : tablette en bois pour l'écriture
• Le Hizb : portion quotidienne du Coran
• Méthodes : répétition et mémorisation
• Discipline stricte et respect de l'enseignant"""
    )
    
    create_content_slide(
        prs,
        "Programme du Msid",
        """• Mémorisation du Saint Coran (objectif principal)
• Apprentissage de la lecture et écriture en arabe
• Règles de Tajwid (récitation correcte)
• Bases de la jurisprudence islamique (Fiqh)
• Valeurs morales et comportementales"""
    )
    
    create_content_slide(
        prs,
        "Rôle Social et Culturel",
        """• Préservation de l'identité religieuse et culturelle
• Transmission des valeurs islamiques
• Lieu de socialisation pour les enfants
• Formation de la mémoire collective marocaine
• Valeurs : respect, discipline, persévérance"""
    )
    
    # === SLIDES SUR L'ÉCOLE MODERNE ===
    create_title_slide(prs, "II. L'École Moderne", "")
    
    create_content_slide(
        prs,
        "Émergence et Développement",
        """• Introduction pendant le Protectorat (1912-1956)
• Expansion après l'indépendance
• Réformes successives de modernisation
• Généralisation de l'enseignement obligatoire
• Objectif : former des citoyens compétents"""
    )
    
    create_content_slide(
        prs,
        "Structure du Système Éducatif",
        """• Enseignement préscolaire (3-6 ans)
• Enseignement primaire (6 ans)
• Enseignement collégial (3 ans)
• Enseignement secondaire qualifiant (3 ans)
• Enseignement supérieur"""
    )
    
    create_content_slide(
        prs,
        "Programme et Matières",
        """• Langues : Arabe, Français, Anglais
• Mathématiques et Sciences
• Sciences humaines (Histoire, Géographie, Philosophie)
• Éducation islamique
• Éducation physique et Arts
• Informatique et technologies"""
    )
    
    create_content_slide(
        prs,
        "Défis et Enjeux",
        """• Qualité inégale entre régions
• Taux d'abandon scolaire
• Surcharge des classes
• Adaptation aux technologies
• Vision stratégique 2015-2030"""
    )
    
    # === SLIDES SUR LA COMPARAISON ===
    create_title_slide(prs, "III. Comparaison et Complémentarité", "")
    
    create_content_slide(
        prs,
        "Points de Divergence",
        """Objectifs :
  • Msid : Formation religieuse et spirituelle
  • École moderne : Formation académique et professionnelle

Méthodes :
  • Msid : Mémorisation et répétition
  • École moderne : Compréhension et analyse"""
    )
    
    create_content_slide(
        prs,
        "Points de Convergence",
        """• Transmission du savoir et de la connaissance
• Formation des jeunes générations
• Développement de la discipline et du respect
• Préparation à la vie en société
• Valorisation de l'effort et du travail"""
    )
    
    create_content_slide(
        prs,
        "Complémentarité Possible",
        """• Certains élèves fréquentent les deux
• L'école moderne inclut l'éducation islamique
• Reconnaissance mutuelle des valeurs
• Le Msid renforce l'identité culturelle
• L'école moderne apporte les compétences du XXIe siècle
• Ensemble : citoyens équilibrés"""
    )
    
    create_content_slide(
        prs,
        "Vision pour l'Avenir",
        """Pour le Msid :
  • Modernisation des méthodes
  • Amélioration des conditions d'enseignement

Pour l'école moderne :
  • Renforcement des valeurs
  • Intégration de la dimension culturelle

L'avenir : équilibre entre tradition et modernité"""
    )
    
    # === SLIDE ACTIVITÉ ===
    create_content_slide(
        prs,
        "Activité Interactive",
        """Question de réflexion :

"Si vous créiez une école idéale au Maroc, quels éléments 
prendriez-vous du Msid et de l'école moderne ?"

Instructions :
  1. Réflexion individuelle (2 minutes)
  2. Discussion avec votre voisin (3 minutes)
  3. Partage avec la classe"""
    )
    
    # === SLIDE CONCLUSION ===
    create_content_slide(
        prs,
        "Conclusion",
        """• Le Msid : patrimoine éducatif précieux
• L'école moderne : indispensable pour le XXIe siècle
• Ces deux systèmes sont complémentaires
• L'avenir : préserver notre richesse et innover

"من جهل أصله، ضاع مستقبله"
(Celui qui ignore ses origines perd son avenir)"""
    )
    
    # === SLIDE REMERCIEMENTS FINAUX ===
    create_content_slide(
        prs,
        "Merci !",
        """Merci pour votre attention et votre participation.

Merci à Madame Fatima Zahrae El Maamoui.

Merci à vous tous, chers camarades !

والسلام عليكم ورحمة الله وبركاته"""
    )
    
    # === SAUVEGARDE ===
    output_path = '/vercel/sandbox/expose_msid/output/Expose_Msid_Ecole_Moderne.pptx'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    
    print(f"✓ Présentation PowerPoint créée : {output_path}")
    
    # === EXPORT EN IMAGES ===
    images_output_dir = '/vercel/sandbox/expose_msid/output/slides_images'
    print("\nExport des slides en images...")
    export_slides_to_images(output_path, images_output_dir)
    
    return output_path

if __name__ == "__main__":
    generate_powerpoint()
