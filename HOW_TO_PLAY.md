# Terminal Quest : Le Serveur Perdu

Un jeu en terminal où tu apprends les commandes shell courantes en résolvant des énigmes et en trouvant des fichiers cachés.

## Pour commencer

Vérifie que Python 3 est installé, puis lance :

```bash
python3 main.py
```

Aucune dépendance externe : le jeu n'utilise que la bibliothèque standard de Python.

## Options en ligne de commande

| Commande | Description |
|---------|-------------|
| `python3 main.py` | Démarrer le jeu (reprend la dernière sauvegarde si elle existe) |
| `python3 main.py --reset` | Effacer la progression sauvegardée et recommencer à zéro |
| `python3 main.py --level 3-1` | Aller directement à un niveau précis |

## Commandes du jeu

Pendant la partie, tu peux utiliser ces commandes spéciales en plus des commandes habituelles du terminal :

| Commande | Description |
|---------|-------------|
| `hint` | Obtenir un indice pour le niveau en cours (coûte des points) |
| `goal` | Afficher à nouveau l'énigme en cours |
| `check` | Vérifier ta progression sur les objectifs du niveau |
| `score` | Afficher ton score et les niveaux terminés |
| `skip` | Passer le niveau en cours |
| `help` | Afficher les commandes du jeu |
| `quit` | Sauvegarder et quitter |

## Comment ça marche

- Chaque niveau crée un **dossier isolé** avec des fichiers et des dossiers à explorer.
- Tu résous les énigmes avec de **vraies commandes du terminal** (`ls`, `cd`, `cat`, `grep`, etc.).
- Le jeu vérifie si tu as atteint les objectifs du niveau après chaque commande.
- Tu gagnes des points en terminant les niveaux, avec des bonus de rapidité et des pénalités pour les indices.
- La progression est sauvegardée automatiquement dans `~/.terminal_quest_save.json`.

## Chapitres

1. **Premiers pas** — `pwd`, `ls`, `ls -a`, `cd`, `cd ..`
2. **Créer et détruire** — `touch`, `mkdir`, `mkdir -p`, `rm`, `rm -r`
3. **Lire et écrire** — `cat`, `echo >`, `tail`, `echo >>`
4. **Déplacer et copier** — `mv`, `cp`, jokers (`*.log`)
5. **Chercher** — `grep`, `grep -r`, `find`, `find -type -name`
6. **Tubes et puissance** — `|`, `wc`, `sort`, `uniq`, redirection de sortie
7. **Le défi final** — un niveau final qui combine tout

## Astuces

- Les fichiers cachés commencent par un point (`.`) — utilise `ls -a` pour les voir.
- Utilise `hint` si tu es bloqué — les indices vont du plus vague au plus précis.
- Le jeu utilise `bash` pour exécuter tes commandes, même si ton shell par défaut est différent.
- Si tu détruis le bac à sable par accident (`rm -rf *`), le jeu le reconstruit pour toi.
- Tu peux toujours taper `goal` pour relire l'énigme en cours.
