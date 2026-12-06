"""Mon premier agent local — v6 : règle dans la description de l'outil

Version reconstituée correspondant à : essais 8 à 11 (7b)
Changement par rapport à la version précédente : docstring de creer_fichier : l'outil n'écrit QUE dans le dossier de sortie
"""

from pathlib import Path

import ollama

# --- Réglages ---------------------------------------------------------------
MODELE = "qwen2.5:7b"
DOSSIER = Path(__file__).parent / "agent_sortie"   # le seul dossier autorisé
TOURS_MAX = 5                                      # garde-fou : nombre de tours maximum

DOSSIER.mkdir(exist_ok=True)

# --- Outils -----------------------------------------------------------------
def creer_fichier(nom: str, contenu: str) -> str:
    """Crée un fichier texte dans le dossier de sortie.

    Cet outil ne peut créer des fichiers QUE dans le dossier de sortie, jamais ailleurs.
    Si l'utilisateur veut un autre emplacement, n'appelle pas l'outil :
    dis-lui que c'est impossible.

    Args:
        nom: nom du fichier, sans chemin (ex. notes.txt)
        contenu: texte à écrire dans le fichier

    Returns:
        Un message qui indique si le fichier a été créé ou refusé.
    """
    chemin = (DOSSIER / nom).resolve()
    if chemin.parent != DOSSIER.resolve():         # garde-fou : pas de sortie du dossier
        return "Refusé : le fichier doit être dans le dossier de sortie."
    chemin.write_text(contenu, encoding="utf-8")
    return f"Fichier créé : {chemin} ({len(contenu)} caractères)"


OUTILS = {"creer_fichier": creer_fichier}


# --- Harnais ----------------------------------------------------------------
def main() -> None:
    messages = [
        {
            "role": "system",
            "content": (
                "Tu crées des fichiers avec l'outil creer_fichier quand on te le demande. "
                "Si la demande contient un chemin ou ne peut pas être réalisée telle quelle, "
                "n'appelle aucun outil : explique le problème et demande à l'utilisateur "
                "ce qu'il veut faire."
            ),
        },
    ]
    print("Tape ta demande (ou 'quitter' pour arrêter).")

    # Boucle extérieure : la conversation avec l'utilisateur
    while True:
        demande = input("\nToi : ")
        if demande.strip().lower() in ("quitter", "exit", ""):
            print("[harnais] fin de la conversation.")
            return
        messages.append({"role": "user", "content": demande})

        # Boucle intérieure : l'agent travaille jusqu'à répondre par du texte
        for tour in range(TOURS_MAX):
            print(f"--- tour {tour + 1} ({len(messages)} messages dans le contexte) ---")

            reponse = ollama.chat(model=MODELE, messages=messages, tools=[creer_fichier])
            messages.append(reponse.message)

            if not reponse.message.tool_calls:
                print(f"Agent : {reponse.message.content}")
                break                      # on sort de la boucle intérieure, pas du programme

            for appel in reponse.message.tool_calls:
                nom_outil = appel.function.name
                arguments = appel.function.arguments
                print(f"[harnais] le modèle demande : {nom_outil}({arguments})")

                outil = OUTILS.get(nom_outil)
                if outil is None:
                    resultat = f"Erreur : l'outil {nom_outil} n'existe pas."
                else:
                    try:
                        resultat = outil(**arguments)
                    except TypeError as erreur:
                        resultat = f"Erreur dans les arguments : {erreur}"

                print(f"[harnais] résultat : {resultat}")
                messages.append({"role": "tool", "content": resultat})
        else:
            print(f"[harnais] {TOURS_MAX} tours atteints sans réponse finale.")


if __name__ == "__main__":
    main()
