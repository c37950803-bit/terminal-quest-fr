import os
import re


def check_goals(goals, sandbox_root, cwd, last_stdout=""):
    """Vérifie tous les objectifs d'un niveau. Retourne (all_passed, results).

    Chaque résultat est un dict avec 'type', 'passed' et 'description'.
    """
    results = []
    all_passed = True

    for goal in goals:
        goal_type = goal["type"]
        passed = False
        description = ""

        if goal_type == "file_exists":
            path = os.path.join(sandbox_root, goal["path"])
            passed = os.path.isfile(path)
            description = f"Fichier présent : {goal['path']}"

        elif goal_type == "file_absent":
            path = os.path.join(sandbox_root, goal["path"])
            passed = not os.path.exists(path)
            description = f"Fichier supprimé : {goal['path']}"

        elif goal_type == "file_contains":
            path = os.path.join(sandbox_root, goal["path"])
            target = goal["value"]
            if os.path.isfile(path):
                with open(path, "r") as f:
                    content = f.read()
                if goal.get("regex"):
                    passed = bool(re.search(target, content))
                else:
                    passed = target in content
            description = f"Le fichier contient le texte attendu : {goal['path']}"

        elif goal_type == "file_moved":
            old_path = os.path.join(sandbox_root, goal["from"])
            new_path = os.path.join(sandbox_root, goal["to"])
            passed = not os.path.exists(old_path) and os.path.isfile(new_path)
            description = f"Fichier déplacé de {goal['from']} vers {goal['to']}"

        elif goal_type == "dir_exists":
            path = os.path.join(sandbox_root, goal["path"])
            passed = os.path.isdir(path)
            description = f"Dossier présent : {goal['path']}"

        elif goal_type == "output_contains":
            target = goal["value"]
            if goal.get("regex"):
                passed = bool(re.search(target, last_stdout))
            else:
                passed = target in last_stdout
            description = f"La sortie de commande contient : {goal['value']}"

        elif goal_type == "file_count":
            path = os.path.join(sandbox_root, goal["path"])
            if os.path.isdir(path):
                count = len(os.listdir(path))
                passed = count == goal["count"]
            description = f"Le dossier {goal['path']} contient {goal['count']} éléments"

        if not passed:
            all_passed = False

        results.append({
            "type": goal_type,
            "passed": passed,
            "description": description,
        })

    return all_passed, results
