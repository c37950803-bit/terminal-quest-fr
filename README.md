# Terminal Quest : Le Serveur Perdu

Jeu éducatif en terminal pour apprendre les commandes shell courantes en résolvant des énigmes et en trouvant des fichiers cachés.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![Licence](https://img.shields.io/badge/Licence-MIT-green)
![Dépendances](https://img.shields.io/badge/Dépendances-aucune-brightgreen)
![Niveaux](https://img.shields.io/badge/Niveaux-28%20en%207%20chapitres-orange)

> **Adaptation française et réécriture : camerouncameroun (GitHub : [c37950803-bit](https://github.com/c37950803-bit))**  
> D'après l'œuvre originale *Terminal Quest: The Lost Server* de **Alexander Haberzettl** (GitHub : [alexanderhaberzettl](https://github.com/alexanderhaberzettl)), distribuée sous licence MIT.

## L'histoire

Tu es un jeune administrateur système. Tu viens de découvrir un ancien serveur oublié dans le sous-sol de ton entreprise. Ce serveur renferme des secrets chiffrés laissés par un hacker légendaire. À travers 28 niveaux, tu explores son système de fichiers, tu résous des énigmes et tu récupères les fragments d'un mot de passe perdu, uniquement avec les commandes du terminal.

## À propos de cette version

Cette version est une adaptation complète en français du jeu original :

- Tous les textes du jeu sont traduits : interface, chapitres, récits, énigmes, indices, messages d'erreur, contenus des fichiers et documentation.
- Les commandes Linux, les options, les noms de fichiers et de dossiers restent en anglais, comme dans un vrai terminal.
- L'interface fonctionne en UTF-8 : les accents et les caractères de dessin s'affichent correctement sous Windows, Linux et macOS.
- Les couleurs ANSI sont activées automatiquement dans la console Windows.
- Le code reste en Python 3 pur, sans aucune dépendance externe.

## Fonctionnalités

- **28 niveaux répartis en 7 chapitres** — de la navigation de base aux tubes complexes.
- **Vrai système de fichiers isolé** — tu utilises de vraies commandes shell dans un dossier temporaire, pas une simulation.
- **Système d'indices progressif** — 3 indices par niveau, du simple coup de pouce à la réponse directe.
- **Sauvegarde automatique** — reprends ta partie là où tu t'étais arrêté.
- **Récits, énigmes et art ASCII colorés** au format ANSI.
- **Zéro dépendance** — seul Python 3 est nécessaire.

## Prérequis

- Python 3.6 ou plus récent.
- Un terminal de type Unix (macOS, Linux ou WSL sous Windows).
- `bash`, utilisé pour exécuter les commandes dans le bac à sable.

## Installation et lancement

```bash
git clone https://github.com/c37950803-bit/terminal-quest.git
cd terminal-quest
python3 main.py
```

Sous Windows, remplace `python3` par `py -3`.

### Options en ligne de commande

| Commande | Rôle |
|---|---|
| `python3 main.py` | Démarrer le jeu ou reprendre la dernière partie sauvegardée |
| `python3 main.py --reset` | Effacer la sauvegarde et recommencer à zéro |
| `python3 main.py --level 3-1` | Commencer directement à un niveau précis |

## Commandes apprises

| Chapitre | Thème | Commandes |
|---|---|---|
| 1 | Premiers pas | `pwd`, `ls`, `ls -a`, `cd`, `cd ..` |
| 2 | Créer et détruire | `touch`, `mkdir`, `mkdir -p`, `rm`, `rm -r` |
| 3 | Lire et écrire | `cat`, `echo >`, `tail`, `echo >>` |
| 4 | Déplacer et copier | `mv`, `cp`, jokers (`*.log`) |
| 5 | Chercher | `grep`, `grep -r`, `find`, `find -type -name` |
| 6 | Tubes et puissance | `\|`, `wc`, `sort`, `uniq`, redirection de sortie |
| 7 | Le défi final | Toutes les commandes réunies dans une énigme à plusieurs étapes |

## Commandes du jeu

En plus des commandes Linux, le jeu accepte ces commandes spéciales :

| Commande | Rôle |
|---|---|
| `hint` | Obtenir un indice pour le niveau en cours (coûte des points) |
| `goal` | Afficher à nouveau l'énigme en cours |
| `check` | Vérifier la progression sur les objectifs du niveau |
| `score` | Afficher le score et les niveaux terminés |
| `skip` | Passer le niveau en cours |
| `help` | Afficher l'aide des commandes du jeu |
| `quit` | Sauvegarder et quitter |

## Structure du projet

```
main.py                 point d'entrée et options en ligne de commande
engine/
  game.py               boucle de jeu, niveau courant, commandes du jeu
  renderer.py           affichage couleur ANSI, cadres, écrans de titre
  sandbox.py            dossier temporaire isolé pour chaque niveau
  validator.py          vérification des objectifs d'un niveau
  hint_system.py        indices progressifs
  score.py              score, bonus, pénalités et sauvegarde
  level_loader.py       chargement des niveaux JSON
levels/
  chapter1_basics.json  à chapter7_boss.json : 28 niveaux
README.md               ce fichier
HOW_TO_PLAY.md          guide complet du joueur
LICENSE                 licence MIT
```

La progression est enregistrée dans `~/.terminal_quest_save.json`.

## Documentation

- [HOW_TO_PLAY.md](HOW_TO_PLAY.md) : guide du joueur (options, commandes du jeu, astuces).
- [ARCHITECTURE.md](ARCHITECTURE.md) : fonctionnement interne (boucle de jeu, bac à sable, validation, score, format des niveaux).

## Licence et attribution

Ce projet est distribué sous **licence MIT**. Le texte complet figure dans le fichier [LICENSE](LICENSE).

Conformément à la licence MIT, les mentions de droits d'auteur sont conservées :

- **Œuvre originale** : Copyright (c) Alexander Haberzettl — *Terminal Quest: The Lost Server*, dépôt original : `https://github.com/alexanderhaberzettl/terminal-quest`.
- **Adaptation française** : Copyright (c) 2026 camerouncameroun (c37950803-bit) — traduction complète, corrections d'encodage et documentation.

Toute copie ou réutilisation doit conserver ces mentions et le texte de la licence MIT.
