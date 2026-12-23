import json
import os


class Level:
    def __init__(self, data):
        self.id = data["id"]
        self.chapter = data["chapter"]
        self.title = data["title"]
        self.narrative = data["narrative"]
        self.riddle = data["riddle"]
        self.commands_taught = data.get("commands_taught", [])
        self.sandbox = data["sandbox"]
        self.goals = data["goals"]
        self.hints = data.get("hints", [])
        self.points = data.get("points", 10)
        self.par_time_seconds = data.get("par_time_seconds", 120)


def load_levels(levels_dir):
    """Charge tous les niveaux depuis les fichiers JSON du dossier levels.

    Retourne une liste d'objets Level triés par id.
    """
    levels = []

    for filename in sorted(os.listdir(levels_dir)):
        if not filename.endswith(".json"):
            continue

        filepath = os.path.join(levels_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        for level_data in data.get("levels", []):
            levels.append(Level(level_data))

    levels.sort(key=lambda l: (l.chapter, l.id))
    return levels


def get_chapter_title(chapter_num):
    """Retourne le titre d'un chapitre à partir de son numéro."""
    titles = {
        1: "Premiers pas — Apprendre à voir",
        2: "Créer et détruire — Façonner le monde",
        3: "Lire et écrire — Le pouvoir des mots",
        4: "Déplacer et copier — Réorganiser la réalité",
        5: "Chercher — Trouver l'introuvable",
        6: "Tubes et puissance — Enchaîner les commandes",
        7: "Le défi final — L'épreuve du maître",
    }
    return titles.get(chapter_num, f"Chapitre {chapter_num}")
