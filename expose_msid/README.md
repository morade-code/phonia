# Exposé : Le Msid et l'École Moderne au Maroc

## 📋 Description

Ce projet génère automatiquement tous les documents nécessaires pour votre exposé sur l'école traditionnelle coranique (Msid) et l'école moderne au Maroc.

## 🎯 Contenu de l'exposé

L'exposé comprend :
- **Remerciements** à Mme Fatima Zahrae El Maamoui
- **Introduction** au sujet
- **Partie I** : Le Msid (École Traditionnelle Coranique)
- **Partie II** : L'École Moderne au Maroc
- **Partie III** : Comparaison et Complémentarité
- **Activité interactive** pour les élèves
- **Conclusion** complète
- **Remerciements finaux** aux camarades

## 📦 Fichiers générés

Le script génère automatiquement :

1. **Document Word** (`Expose_Msid_Ecole_Moderne.docx`)
   - Format imprimable en noir et blanc
   - Design clair et professionnel
   - Images illustratives
   - Tableaux et mise en forme soignée

2. **Présentation PowerPoint** (`Expose_Msid_Ecole_Moderne.pptx`)
   - Slides professionnelles
   - Contenu structuré et lisible
   - Couleurs adaptées à la projection

3. **Slides en images PNG** (dossier `slides_images/`)
   - Chaque slide exportée en image
   - Format PNG haute qualité
   - Numérotation automatique

4. **Vidéo de synthèse** (`Synthese_Expose_Msid.mp4`)
   - Résumé visuel de l'exposé
   - Durée : environ 45 secondes
   - À projeter à la fin de la présentation

## 🚀 Utilisation

### Génération de tous les fichiers

```bash
cd /vercel/sandbox/expose_msid
python3 generate_all.py
```

### Génération individuelle

Si vous souhaitez générer un seul type de fichier :

```bash
# Document Word uniquement
python3 generate_word.py

# Présentation PowerPoint uniquement
python3 generate_ppt.py

# Vidéo uniquement
python3 generate_video.py
```

## 📁 Structure du projet

```
expose_msid/
├── content.py              # Contenu complet de l'exposé
├── generate_word.py        # Générateur de document Word
├── generate_ppt.py         # Générateur de présentation PowerPoint
├── generate_video.py       # Générateur de vidéo
├── generate_all.py         # Script principal
├── README.md              # Ce fichier
├── images/                # Images générées
└── output/                # Fichiers finaux
    ├── Expose_Msid_Ecole_Moderne.docx
    ├── Expose_Msid_Ecole_Moderne.pptx
    ├── Synthese_Expose_Msid.mp4
    └── slides_images/     # Slides en PNG
```

## ✏️ Personnalisation

### Modifier le contenu

Éditez le fichier `content.py` pour personnaliser :
- Les textes de l'exposé
- Les remerciements
- L'activité interactive
- La conclusion

### Ajouter votre nom

Dans le fichier `content.py`, remplacez `[Votre Nom]` par votre véritable nom.

## 🎨 Caractéristiques

### Document Word
- ✅ Design professionnel et clair
- ✅ Imprimable en noir et blanc
- ✅ Images illustratives intégrées
- ✅ Tableaux pour l'activité
- ✅ Mise en page soignée

### Présentation PowerPoint
- ✅ 24 slides structurées
- ✅ Couleurs professionnelles
- ✅ Texte lisible et aéré
- ✅ Exportable en images PNG

### Vidéo de synthèse
- ✅ Résumé visuel complet
- ✅ Transitions fluides
- ✅ Texte clair et lisible
- ✅ Format MP4 compatible

## 📖 Conseils pour la présentation

1. **Avant la présentation**
   - Imprimez le document Word pour le distribuer
   - Testez la présentation PowerPoint
   - Vérifiez que la vidéo fonctionne

2. **Pendant la présentation**
   - Utilisez les slides PowerPoint comme support
   - Expliquez l'activité interactive oralement
   - Laissez le temps aux élèves de participer

3. **À la fin**
   - Projetez la vidéo de synthèse
   - Répondez aux questions
   - Distribuez le document Word

## 🎓 Objectifs pédagogiques

- Comprendre l'histoire de l'éducation au Maroc
- Comparer deux systèmes éducatifs
- Réfléchir à la complémentarité tradition/modernité
- Développer l'esprit critique
- Participer activement à une discussion

## 📞 Support

Si vous rencontrez des problèmes :
1. Vérifiez que toutes les bibliothèques Python sont installées
2. Assurez-vous d'avoir les permissions d'écriture dans le dossier
3. Consultez les messages d'erreur pour identifier le problème

## 📝 Licence

Ce projet est créé pour un usage éducatif dans le cadre d'un exposé scolaire.

---

**Bonne présentation ! 🎉**

والسلام عليكم ورحمة الله وبركاته
