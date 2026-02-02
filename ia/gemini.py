import os
import json
import re
from dotenv import load_dotenv
from google import genai
from ia.prompts import META_PROMPT

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Clé API Gemini introuvable dans le fichier .env")

client = genai.Client(api_key=API_KEY)

def analyser_stage(texte_utilisateur):
    """
    Analyse le texte de stage et extrait intelligemment les informations
    Retourne un dictionnaire JSON structuré avec détection automatique
    """
    # Construire le prompt avec instructions claires
    prompt = f"""
{META_PROMPT}

--- TEXTE FOURNI PAR L'ÉTUDIANT ---
{texte_utilisateur}
---

**INSTRUCTIONS IMPORTANTES :**
1. Analyse le texte et extrais TOUTES les informations disponibles
2. Ne crée pas d'informations qui ne sont pas dans le texte
3. Pour les champs manquants, utilise "Non spécifié"
4. Pour les listes vides, utilise []
5. Formate les dates et durées de manière cohérente
6. Le sujet du stage doit être un titre concis basé sur la description

**FORMAT DE RÉPONSE EXIGÉ :**
Réponds UNIQUEMENT avec un objet JSON valide.
Le JSON doit avoir cette structure exacte :
{{
  "is_stage": true/false,
  "informations": {{
    "nom_etudiant": "string",
    "filiere": "string",
    "universite": "string",
    "entreprise": "string",
    "encadrant_academique": "string",
    "maitre_stage": "string",
    "duree": "string",
    "periode": "string",
    "lieu": "string",
    "sujet_stage": "string",
    "annee_universitaire": "string"
  }},
  "contenu": {{
    "remerciements": "string",
    "introduction": "string",
    "description_detaille": "string",
    "missions": ["string", "string", ...],
    "technologies": ["string", "string", ...],
    "competences_techniques": "string",
    "competences_organisationnelles": "string",
    "competences_relationnelles": "string",
    "difficultes": "string",
    "conclusion": "string"
  }}
}}

**COMMENCE TA RÉPONSE DIRECTEMENT PAR {{**
"""

    try:
        # Appel à l'API Gemini
        response = client.models.generate_content(
            model="gemini-1.5-flash",  # Modèle plus stable
            contents=prompt,
            generation_config={
                "temperature": 0.3,  # Moins créatif, plus factuel
                "max_output_tokens": 4000,
            }
        )

        response_text = response.text.strip()
        
        # Nettoyer la réponse
        response_text = response_text.replace('```json', '').replace('```', '').strip()
        
        # Vérifier si la réponse commence par un JSON
        if not response_text.startswith('{'):
            # Chercher le premier { dans le texte
            start_idx = response_text.find('{')
            if start_idx != -1:
                response_text = response_text[start_idx:]
            else:
                return {"error": "Format de réponse invalide", "raw_text": response_text}
        
        # Extraire le JSON
        try:
            data = json.loads(response_text)
        except json.JSONDecodeError:
            # Essayer d'extraire avec regex
            match = re.search(r'(\{.*\})', response_text, re.DOTALL)
            if match:
                data = json.loads(match.group(1))
            else:
                return {"error": "Impossible de parser la réponse JSON", "raw_text": response_text}
        
        # Validation et nettoyage des données
        if not isinstance(data, dict):
            return {"error": "Réponse n'est pas un objet JSON", "raw_text": response_text}
        
        # Assurer la structure de base
        if "is_stage" not in data:
            data["is_stage"] = True  # Par défaut, considérer comme un stage
        
        # Assurer la structure 'informations'
        if "informations" not in data:
            data["informations"] = {}
        
        # Valeurs par défaut pour les informations
        default_infos = {
            "nom_etudiant": "Non spécifié",
            "filiere": "Non spécifiée",
            "universite": "Non spécifiée",
            "entreprise": "Non spécifiée",
            "encadrant_academique": "Non spécifié",
            "maitre_stage": "Non spécifié",
            "duree": "Non spécifiée",
            "periode": "Non spécifiée",
            "lieu": "Non spécifié",
            "sujet_stage": "Stage académique",
            "annee_universitaire": "Non spécifiée"
        }
        
        for key, default in default_infos.items():
            if key not in data["informations"]:
                data["informations"][key] = default
            elif data["informations"][key] is None:
                data["informations"][key] = default
        
        # Assurer la structure 'contenu'
        if "contenu" not in data:
            data["contenu"] = {}
        
        # Valeurs par défaut pour le contenu
        default_contenu = {
            "remerciements": "",
            "introduction": "",
            "description_detaille": "",
            "missions": [],
            "technologies": [],
            "competences_techniques": "",
            "competences_organisationnelles": "",
            "competences_relationnelles": "",
            "difficultes": "",
            "conclusion": ""
        }
        
        for key, default in default_contenu.items():
            if key not in data["contenu"]:
                data["contenu"][key] = default
        
        # Nettoyer les chaînes de caractères
        for key in data["informations"]:
            if isinstance(data["informations"][key], str):
                data["informations"][key] = data["informations"][key].strip()
        
        for key in data["contenu"]:
            if isinstance(data["contenu"][key], str):
                data["contenu"][key] = data["contenu"][key].strip()
        
        return data
        
    except Exception as e:
        return {
            "error": f"Erreur lors de l'analyse: {str(e)}",
            "is_stage": True,  # Fallback: considérer comme stage
            "informations": {
                "nom_etudiant": "Non spécifié",
                "filiere": "Non spécifiée",
                "universite": "Non spécifiée",
                "entreprise": "Non spécifiée",
                "encadrant_academique": "Non spécifié",
                "maitre_stage": "Non spécifié",
                "duree": "Non spécifiée",
                "periode": "Non spécifiée",
                "lieu": "Non spécifié",
                "sujet_stage": "Stage académique",
                "annee_universitaire": "Non spécifiée"
            },
            "contenu": {
                "remerciements": "Remerciements génériques.",
                "introduction": "Introduction générique du stage.",
                "description_detaille": "Description du stage.",
                "missions": [],
                "technologies": [],
                "competences_techniques": "Compétences techniques développées.",
                "competences_organisationnelles": "Compétences organisationnelles.",
                "competences_relationnelles": "Compétences relationnelles.",
                "difficultes": "Difficultés rencontrées.",
                "conclusion": "Conclusion du stage."
            }
        }