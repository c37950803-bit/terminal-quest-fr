# Fonctionnement de Terminal Quest

Ce document explique comment le jeu fonctionne à l'intérieur : le parcours d'une commande, le bac à sable, la validation des objectifs, le score et le format des niveaux.

## Vue d'ensemble

Le jeu est une boucle interactive en ligne de commande, écrite en Python 3 pur (bibliothèque standard uniquement). Chaque niveau fournit :

1. un **bac à sable** : un dossier temporaire rempli de fichiers et de dossiers ;
2. une **énigme** : un texte à lire ;
3. des **objectifs** : des conditions à remplir pour gagner le niveau ;
4. des **indices** : trois aides progressives.

Le joueur tape de vraies commandes shell (`ls`, `cat`, `grep`, `find`, ...) exécutées par `bash` dans le dossier du niveau. Le jeu vérifie les objectifs après chaque commande. Quand tous les objectifs sont remplis, le niveau est terminé.

## Démarrage

Le point d'entrée est `main.py`.

1. `_forcer_utf8()` règle l'entrée et la sortie standard en UTF-8 (accents et dessins corrects sous Windows).
2. `argparse` lit les options `--reset` et `--level`.
3. `load_levels("levels/")` lit tous les fichiers `.json` du dossier `levels/`, crée un objet `Level` par entrée et trie la liste par `(chapter, id)`.
4. `Game(levels).run()` lance la boucle principale.
5. Si une sauvegarde existe (`~/.terminal_quest_save.json`) et que `--level` n'est pas fourni, le jeu reprend au niveau qui suit le dernier niveau terminé. Sinon, il commence au premier niveau.

## Boucle de jeu

`engine/game.py` contient la classe `Game`.

### Déroulement d'un niveau (`_play_level`)

1. `Sandbox.create(level.sandbox)` crée le dossier temporaire du niveau.
2. `HintSystem(level.hints)` initialise les indices.
3. `ScoreTracker.start_level()` enregistre l'heure de début (pour le bonus de rapidité).
4. Le jeu affiche le récit, l'énigme et la barre de score.
5. Boucle de saisie :
   - vérifier que le bac à sable existe encore (`is_intact()`) ; sinon, le reconstruire ;
   - lire la commande avec `input()` ;
   - traiter les méta-commandes (`hint`, `goal`, `check`, `score`, `skip`, `help`, `quit`) ;
   - traiter `cd` dans le jeu (pour suivre le dossier courant) ;
   - exécuter les autres commandes avec `bash -c` ;
   - vérifier les objectifs avec `check_goals()` ;
   - si tout est réussi : calculer les points, sauvegarder, passer au niveau suivant.

### Exécution d'une commande (`_execute_command`)

- `subprocess.run(["bash", "-c", cmd], cwd=current_cwd, timeout=10)`.
- La variable `HOME` pointe sur la racine du bac à sable.
- La sortie standard est capturée dans `last_stdout` : les objectifs de type `output_contains` lisent cette valeur.
- Une commande qui dépasse 10 secondes est interrompue.

### Commande `cd`

`cd` n'est pas exécutée dans un sous-processus : le jeu garde le dossier courant dans `current_cwd`. `Sandbox.resolve_path()` normalise le chemin et refuse tout chemin qui sort de la racine. Le chemin affiché dans l'invite est calculé par `get_relative_path()`.

## Le bac à sable (`engine/sandbox.py`)

Chaque niveau reçoit un dossier neuf : `<temp>/terminal_quest_<8 caractères aléatoires>`.

- **Création** : `create()` crée les dossiers de `sandbox.dirs` et les fichiers de `sandbox.files` (chemin relatif → contenu texte).
- **Isolation** : tout est exécuté avec `cwd` à l'intérieur du bac à sable et `HOME` pointé sur sa racine. `cd` ne peut pas en sortir.
- **Nettoyage** : `teardown()` supprime le dossier. Il est appelé à la fin du jeu, à la création du niveau suivant, et à la sortie du programme (`atexit` et `SIGTERM`).
- **Reconstruction** : si la racine a été supprimée pendant la partie (par exemple avec `rm -rf`), `is_intact()` renvoie `False` et `rebuild()` recrée le niveau.

Limite : les commandes shell ont les droits de l'utilisateur qui lance le jeu. Le bac à sable isole les fichiers du jeu, pas le système. Ne lance pas de commandes destructrices hors du dossier du niveau.

## Validation des objectifs (`engine/validator.py`)

`check_goals(goals, sandbox_root, cwd, last_stdout)` parcourt la liste `goals` et renvoie `(all_passed, results)`. Types disponibles :

| Type | Champs | Condition de réussite |
|---|---|---|
| `file_exists` | `path` | Le fichier existe dans le bac à sable |
| `file_absent` | `path` | Le fichier n'existe plus |
| `file_contains` | `path`, `value`, `regex` (optionnel) | Le fichier contient le texte ou correspond à l'expression régulière |
| `file_moved` | `from`, `to` | `from` n'existe plus et `to` est un fichier |
| `dir_exists` | `path` | Le dossier existe |
| `output_contains` | `value`, `regex` (optionnel) | La sortie de la dernière commande contient le texte ou correspond à l'expression régulière |
| `file_count` | `path`, `count` | Le dossier contient exactement `count` éléments |

La méta-commande `check` affiche chaque objectif avec ✓ ou ✗.

## Score et sauvegarde (`engine/score.py`)

`ScoreTracker` gère :

- **Points de base** : `level.points` (10 par défaut).
- **Bonus de rapidité** : +50 % des points de base si le niveau est fini avant `par_time_seconds`.
- **Pénalité d'indice** : −10 points par indice utilisé ; le total d'un niveau ne descend pas sous 0.
- **Sauvegarde** : `~/.terminal_quest_save.json` contient `total_score`, `levels_completed` et `last_completed_level`.

`--reset` supprime ce fichier.

## Indices (`engine/hint_system.py`)

`HintSystem` stocke la liste `hints` du niveau et un compteur `hints_used`. Chaque appel à `get_next_hint()` renvoie l'indice suivant, ou `None` quand la liste est épuisée. Le compteur sert aussi à la pénalité de score.

## Affichage (`engine/renderer.py`)

- Couleurs ANSI (classe `Color`) ; sous Windows, `enable_windows_ansi()` active les codes couleur dans la console.
- Fonctions d'affichage : `print_title()`, `print_chapter_intro()`, `print_level_intro()`, `print_score_bar()`, `print_completion()`, `print_game_over()`, `prompt_string()`.
- `box()` dessine un cadre autour d'un texte ; `header()` centre un titre ; `clear_screen()` efface l'écran (`cls` sous Windows, `clear` ailleurs).

## Format d'un niveau

Les niveaux sont dans `levels/chapter*.json`. Chaque fichier contient `{"levels": [...]}`. Exemple :

```json
{
  "id": "1-1",
  "chapter": 1,
  "title": "La salle noire",
  "narrative": "Tu démarres l'ancien serveur...",
  "riddle": "Où suis-je ? ...",
  "commands_taught": ["pwd"],
  "sandbox": {
    "dirs": ["archives", "logs"],
    "files": {"welcome.txt": "Bienvenue sur le Serveur Perdu."}
  },
  "goals": [{"type": "output_contains", "value": "/"}],
  "hints": ["...", "...", "..."],
  "points": 10,
  "par_time_seconds": 60
}
```

### Ajouter un niveau

1. Ajoute une entrée dans le fichier du chapitre voulu (ou crée un nouveau `chapterN_*.json`).
2. Donne un `id` unique du type `N-M`.
3. Décris `sandbox`, `goals`, `hints`, `points` et `par_time_seconds`.
4. Relance le jeu : le niveau est chargé automatiquement.

## Structure des dossiers

```
main.py                 point d'entrée, options --reset et --level
engine/
  game.py               boucle de jeu, méta-commandes, cd, exécution bash
  renderer.py           affichage couleur ANSI
  sandbox.py            dossier temporaire isolé par niveau
  validator.py          vérification des objectifs
  hint_system.py        indices progressifs
  score.py              score, bonus, pénalités, sauvegarde
  level_loader.py       chargement des niveaux JSON
levels/
  chapter1_basics.json  à chapter7_boss.json : 28 niveaux, 7 chapitres
```
