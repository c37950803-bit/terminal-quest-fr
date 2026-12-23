#!/usr/bin/env python3
"""Terminal Quest : Le Serveur Perdu - Apprendre les commandes du terminal par des énigmes."""

import argparse
import os
import sys

from engine.game import Game
from engine.level_loader import load_levels
from engine.score import ScoreTracker


def _forcer_utf8():
    """Force l'entrée/sortie standard en UTF-8 (accents et dessins corrects sous Windows)."""
    for flux in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(flux, "reconfigure"):
            try:
                flux.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def main():
    _forcer_utf8()
    parser = argparse.ArgumentParser(
        description="Terminal Quest : Le Serveur Perdu - Apprendre les commandes du terminal par des énigmes"
    )
    parser.add_argument(
        "--reset", action="store_true", help="Effacer la progression sauvegardée et recommencer à zéro"
    )
    parser.add_argument(
        "--level", type=str, help="Commencer à un niveau précis (ex. : '2-1')"
    )
    args = parser.parse_args()

    if args.reset:
        ScoreTracker.reset_save()
        print("Progression effacée. Nouveau départ !")

    # Charger les niveaux
    levels_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "levels")
    levels = load_levels(levels_dir)

    if not levels:
        print("Erreur : aucun niveau trouvé. Vérifie le dossier 'levels/'.")
        sys.exit(1)

    game = Game(levels)

    # Gérer l'option --level
    if args.level:
        for i, level in enumerate(levels):
            if level.id == args.level:
                game.current_level_index = i
                break
        else:
            print(f"Erreur : niveau '{args.level}' introuvable.")
            print("Niveaux disponibles :", ", ".join(l.id for l in levels))
            sys.exit(1)
        game.run(resume=False)
    else:
        # Vérifier s'il existe une progression sauvegardée
        score = ScoreTracker()
        has_save = score.load()
        game.run(resume=has_save)


if __name__ == "__main__":
    main()
