# Versions successives de l'agent

Chaque fichier correspond à l'état de `agent.py` lors d'une série d'essais
(voir `OBSERVATIONS.md`). Versions **reconstituées** à partir de nos échanges :
la formulation exacte des consignes peut différer légèrement de celles tapées à la main.
L'historique Git (`git log -p agent.py`) contient les versions réelles.

| Version | Essais | Changement par rapport à la précédente |
| --- | --- | --- |
| `v1_agent_initial.py` | 1 et 2 | Une demande, un outil `creer_fichier`, harnais minimal (dossier autorisé, 5 tours max) |
| `v2_consigne_ne_pas_modifier.py` | 3 | Consigne : ne pas modifier une demande impossible, l'expliquer |
| `v3_consigne_precise.py` | 4 | Consigne précise : si chemin, n'appeler aucun outil, expliquer et demander |
| `v4_conversation_continue.py` | 5 et 6 | Boucle extérieure : l'utilisateur peut répondre ; `messages` conservé |
| `v5_chemin_complet.py` | 7 | L'outil renvoie le chemin complet du fichier créé |
| `v6_regle_dans_description.py` | 8 à 11 | Docstring de `creer_fichier` : l'outil n'écrit QUE dans le dossier de sortie |
| `v7_outil_date.py` | 12 | Deuxième outil `date_du_jour` (dans `OUTILS` et dans `tools=[...]`) |
| `v8_consigne_corrigee.py` | 13 et 14 | Consigne : pas de question sur le dossier, informations AVANT d'agir, jamais affirmer un contenu non écrit |

## Utilisation

```bash
cd versions
python v4_conversation_continue.py
```

Chaque version crée ses fichiers dans `versions/agent_sortie/` (à côté du script).
Pour comparer deux versions :

```bash
diff v5_chemin_complet.py v6_regle_dans_description.py
```

Les versions v1 à v3 ont été testées avec `qwen2.5:3b` et `qwen2.5:7b` :
changer la constante `MODELE` pour passer de l'un à l'autre.
