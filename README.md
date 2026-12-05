# Mon premier agent local

Exercice d'apprentissage : construire un agent IA minimal, entièrement en local, pour comprendre
comment fonctionnent la boucle, les outils, le contexte et le harnais.

L'agent discute avec l'utilisateur et peut créer (ou remplacer) un fichier texte dans un dossier
autorisé.

## Composition de l'agent

**agent = modèle en cours d'exécution + harnais + outils + contexte**

| Élément | Dans ce projet |
| --- | --- |
| Modèle | `qwen2.5:7b` (ou `qwen2.5:3b`) servi par [Ollama](https://ollama.com), sur le processeur |
| Harnais | `agent.py` : la boucle qui appelle le modèle, exécute les outils et lui renvoie les résultats |
| Outil | `creer_fichier(nom, contenu)` : écrit un fichier texte dans `agent_sortie/` |
| Contexte | la liste `messages` : prompt système, conversation, demandes et résultats d'outils |

## Fonctionnement du harnais

- **Boucle extérieure** : la conversation avec l'utilisateur (`quitter` pour arrêter).
- **Boucle intérieure** : l'agent travaille (appels au modèle et aux outils) jusqu'à répondre
  par du texte, puis redonne la main à l'utilisateur.
- **Garde-fous** :
  - un seul dossier autorisé (`agent_sortie/`), vérifié sur le chemin final ;
  - 5 tours maximum par demande ;
  - outil inconnu ou arguments faux renvoyés au modèle comme une erreur.
- **Traçabilité** : les lignes `[harnais]` affichent chaque demande d'outil et son résultat,
  ainsi que la taille du contexte à chaque tour.

## Comment l'agent est guidé

- **Prompt système** : comportement général (si la demande contient un chemin ou ne peut pas être
  réalisée telle quelle, ne pas appeler d'outil, expliquer et demander).
- **Description de l'outil** (docstring) : l'outil n'écrit que dans le dossier de sortie.
- **Résultat de l'outil** : renvoie le chemin complet du fichier créé.
- **Code du harnais** : les garde-fous, qui s'appliquent quoi que fasse le modèle.

## Installation

Prérequis : Linux, Python 3, Git.

```bash
# Ollama et le modèle
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5:7b

# Projet
git clone https://github.com/JulienBreton/mon-premier-agent-local.git
cd mon-premier-agent-local
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Mémoire nécessaire (modèle en 4 bits) : environ 2 à 3 Go pour le 3b, 5 à 6 Go pour le 7b.

## Utilisation

```bash
source .venv/bin/activate
python agent.py
```

Exemple :

```
Toi : crée un fichier courses.txt avec 5 fruits
--- tour 1 (2 messages dans le contexte) ---
[harnais] le modèle demande : creer_fichier({'nom': 'courses.txt', 'contenu': '...'})
[harnais] résultat : Fichier créé : .../agent_sortie/courses.txt (40 caractères)
--- tour 2 (4 messages dans le contexte) ---
Agent : Le fichier `courses.txt` a été créé [...]
```

Pour changer de modèle, modifier la constante `MODELE` en haut de `agent.py`.

## Journal des essais

Les essais, prédictions, résultats et leçons sont consignés dans [OBSERVATIONS.md](OBSERVATIONS.md) :
comparaison 3b / 7b, piège du chemin `../../`, effet du prompt système, mensonges de l'agent
et corrections apportées au harnais.

## Prochaines étapes

- Outil `date_du_jour()`.
- Outil `lire_fichier(nom)` pour que l'agent vérifie lui-même son travail.
- Description de `creer_fichier` complétée pour la modification de fichiers.
- Plus tard : un agent qui lance un test Selenium et explique les échecs.
