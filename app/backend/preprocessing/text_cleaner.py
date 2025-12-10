import re
import unicodedata

def clean_text(text: str, remove_accents: bool = True) -> str:
    """
    Nettoie le texte utilisateur :
    - Met en minuscules
    - Optionnel : supprime accents
    - Supprime caractères spéciaux inutiles
    - Supprime espaces multiples
    """
    if not text:
        return ""

    # Mise en minuscules
    text = text.lower()

    # Normalisation Unicode
    text = unicodedata.normalize("NFKC", text)

    # Option : Supprimer accents
    if remove_accents:
        text = "".join([c for c in text if not unicodedata.combining(c)])

    # Supprimer caractères non alphanumériques + ponctuation basique
    text = re.sub(r"[^\w\s\?\!\.,;:/\-]", " ", text, flags=re.UNICODE)

    # Supprimer espaces multiples
    text = re.sub(r"\s+", " ", text).strip()

    return text
