---
name: voix-officielle
description: Utiliser la voix française V9 de référence par défaut pour créer, reprendre ou comparer une voix off, une narration de Short, vidéo YouTube, Reel, podcast, démo ou publicité, tous projets confondus. Déclencher aussi sur « voix officielle » ou « voix V9 ». Respecter toute demande explicite de voix différente.
---

# Voix officielle V9

Utiliser les quatre profils de diction V9. Les enregistrements de référence restent privés. Si une référence locale est disponible, la consulter pour contrôler la diction.

## Produire

Sous Windows avec Python 3.12, numpy, onnxruntime (testé en 1.27.0) et FFmpeg dans le PATH. Installer Piper et le modèle une fois selon la section Installation. Aucun envoi réseau ni coût de synthèse. Depuis le répertoire de travail du projet, en PowerShell :

~~~powershell
$outil = Join-Path $HOME '.codex/skills/voix-officielle/scripts/voix.py'
python -B $outil narration.wav --texte narration.txt
~~~

Choisir un nom de sortie libre. Fournir un fichier UTF-8, une phrase complète par ligne. Écrire les nombres, unités et sigles comme ils doivent se prononcer. Conserver les chiffres et la ponctuation usuels dans les sous-titres. Le fichier texte est obligatoire.

Pour piloter la diction, préfixer au besoin une ligne avec un profil suivi de |. Exemple :

~~~text
ouverture|Votre maison se vend trois cent mille euros.
fluide|Combien vous restera-t-il une fois tous les frais déduits.
pose|Si on ajoute cinq mille euros pour les autres frais, quelle somme allez-vous vraiment toucher.
conclusion|Il vous reste cent vingt mille euros.
~~~

Les six prises V9 suivent ouverture, fluide, fluide, fluide, pose, conclusion. Réglages exacts dans scripts/voix.py. Par défaut fluide. --pause 350 ajoute 350 ms entre prises, ajuster selon les silences déjà présents. Pour une vidéo longue travailler par passages. Conserver les WAV retenus, la synthèse est variable.

## Direction et contrôle

Français parisien sobre, timbre féminin SIWIS, intonation peu montante et fins posées. Enchaîner les mots jusqu’à une vraie articulation syntaxique. Éviter les pauses avant ou après les montants, les voyelles étirées comme dans « à la banque » et les effets publicitaires. Pour une question trop montante essayer un point dans le texte de synthèse. Déplacer le montant en fin de phrase si nécessaire sans changer le sens. Conserver tout texte explicitement imposé.

Écouter à sec puis dans le mix. Comparer à la référence et reprendre les passages gênants par phrase entière. Préférer une nouvelle prise aux étirements, changements de hauteur ou accélérations. Ne pas remplacer SIWIS par Kokoro, Tom ou une voix système sans demande. Vérifier les chiffres, la durée, les raccords et la synchronisation des sous-titres. Garder la musique sous la voix. Livrer le WAV stéréo 48 kHz ou intégrer au format demandé. Distinguer une validation audio d’une autorisation de diffusion. La fiche assets/MODEL_CARD documente le jeu de données. Vérifier les droits applicables aux médias avant diffusion commerciale.

## Installation

Depuis la racine du skill, avec FFmpeg disponible dans le PATH, exécuter une fois sous PowerShell avec accès réseau.

~~~powershell
python -m pip install piper-tts==1.3.0
python -m piper.download_voices --download-dir assets fr_FR-siwis-medium
~~~

Modèle [Piper SIWIS](https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium), données [SIWIS French Speech Synthesis Database](https://datashare.is.ed.ac.uk/handle/10283/2353) sous CC BY 4.0 selon assets/MODEL_CARD. Aucun enregistrement ni musique ne figure dans le dépôt.
