import os
import subprocess
import shlex

from engine import renderer
from engine.sandbox import Sandbox
from engine.validator import check_goals
from engine.hint_system import HintSystem
from engine.score import ScoreTracker
from engine.level_loader import get_chapter_title


class Game:
    def __init__(self, levels):
        self.levels = levels
        self.sandbox = Sandbox()
        self.score = ScoreTracker()
        self.current_cwd = None
        self.current_level_index = 0
        self.hint_system = None
        self.last_stdout = ""
        self.running = True

    def run(self, resume=False):
        """Boucle principale du jeu."""
        renderer.print_title()

        if resume and self.score.load():
            # Trouver le niveau qui suit le dernier niveau terminé
            found = False
            for i, level in enumerate(self.levels):
                if level.id == self.score.last_completed_level:
                    self.current_level_index = i + 1
                    found = True
                    break
            if found and self.current_level_index < len(self.levels):
                renderer.info(
                    f"\n  Reprise au niveau {self.levels[self.current_level_index].id} "
                    f"(Score : {self.score.total_score})\n"
                )
            elif found:
                renderer.success("\n  Tu as déjà terminé tous les niveaux !")
                renderer.print_game_over(
                    self.score.total_score,
                    self.score.levels_completed,
                    len(self.levels),
                )
                return
            else:
                self.current_level_index = 0
        else:
            input(
                renderer.colorize(
                    "\n  Appuie sur ENTRÉE pour commencer ta quête...\n", renderer.Color.DIM
                )
            )

        last_chapter = None

        while self.running and self.current_level_index < len(self.levels):
            level = self.levels[self.current_level_index]

            # Afficher l'introduction du chapitre quand il change
            if level.chapter != last_chapter:
                renderer.print_chapter_intro(
                    level.chapter, get_chapter_title(level.chapter)
                )
                last_chapter = level.chapter

            self._play_level(level)

            if not self.running:
                break

            self.current_level_index += 1

        if self.running:
            renderer.print_game_over(
                self.score.total_score,
                self.score.levels_completed,
                len(self.levels),
            )

        self.sandbox.teardown()

    def _play_level(self, level):
        """Jouer un seul niveau."""
        # Préparer le bac à sable
        self.sandbox.create(level.sandbox)
        self.current_cwd = self.sandbox.root
        self.hint_system = HintSystem(level.hints)
        self.last_stdout = ""
        self.score.start_level()

        # Afficher l'introduction du niveau
        renderer.print_level_intro(
            level.id, level.title, level.narrative, level.riddle
        )
        renderer.print_score_bar(
            level.id,
            self.score.total_score,
            self.hint_system.get_hints_used(),
            self.hint_system.get_total_hints(),
        )
        renderer.dim(
            "  Tape 'help' pour les commandes, 'hint' pour un indice, 'goal' pour revoir l'énigme\n"
        )

        while self.running:
            # Vérifier l'intégrité du bac à sable
            if not self.sandbox.is_intact():
                renderer.error(
                    "\n  Tu as détruit l'ancien serveur ! Reconstruction depuis la sauvegarde...\n"
                )
                self.sandbox.rebuild(level.sandbox)
                self.current_cwd = self.sandbox.root
                continue

            # Lire la saisie
            rel_path = self.sandbox.get_relative_path(self.current_cwd)
            try:
                cmd = input(renderer.prompt_string(rel_path))
            except (EOFError, KeyboardInterrupt):
                print()
                self.running = False
                return

            cmd = cmd.strip()
            if not cmd:
                continue

            # Gérer les méta-commandes
            if self._handle_meta_command(cmd, level):
                continue

            # Gérer cd spécialement
            if cmd == "cd" or cmd.startswith("cd "):
                self._handle_cd(cmd)
                continue

            # Exécuter la commande dans le bac à sable
            self._execute_command(cmd)

            # Vérifier les objectifs après chaque commande
            all_passed, results = check_goals(
                level.goals, self.sandbox.root, self.current_cwd, self.last_stdout
            )

            if all_passed:
                points, bonus_text = self.score.complete_level(
                    level.points,
                    level.par_time_seconds,
                    self.hint_system.get_hints_used(),
                )
                renderer.print_completion(level.title, points, bonus_text)
                self.score.save(level.id)

                if self.current_level_index < len(self.levels) - 1:
                    try:
                        input(
                            renderer.colorize(
                                "  Appuie sur ENTRÉE pour continuer...\n", renderer.Color.DIM
                            )
                        )
                    except (EOFError, KeyboardInterrupt):
                        self.running = False
                return

    def _handle_meta_command(self, cmd, level):
        """Gérer les méta-commandes du jeu. Retourne True si la commande est traitée."""
        lower = cmd.lower()

        if lower == "hint":
            hint = self.hint_system.get_next_hint()
            if hint:
                renderer.hint_text(f"\n  Indice : {hint}\n")
            else:
                renderer.dim("  Plus aucun indice disponible pour ce niveau.\n")
            return True

        elif lower in ("goal", "objective", "riddle"):
            print()
            renderer.riddle(f"  {level.riddle}")
            print()
            return True

        elif lower == "score":
            print()
            renderer.info(f"  Score total : {self.score.total_score}")
            renderer.info(f"  Niveaux terminés : {self.score.levels_completed}")
            print()
            return True

        elif lower == "skip":
            renderer.dim(f"  Passage du niveau {level.id}...")
            return False  # Laisser la boucle du jeu avancer

        elif lower in ("quit", "exit"):
            renderer.dim("  Adieu, aventurier. Ta progression a été sauvegardée.\n")
            self.running = False
            return True

        elif lower == "help":
            self._print_help()
            return True

        elif lower == "check":
            all_passed, results = check_goals(
                level.goals, self.sandbox.root, self.current_cwd, self.last_stdout
            )
            print()
            for r in results:
                if r["passed"]:
                    renderer.success(f"  ✓ {r['description']}")
                else:
                    renderer.error(f"  ✗ {r['description']}")
            print()
            if all_passed:
                points, bonus_text = self.score.complete_level(
                    level.points,
                    level.par_time_seconds,
                    self.hint_system.get_hints_used(),
                )
                renderer.print_completion(level.title, points, bonus_text)
                self.score.save(level.id)
            return not all_passed  # Si réussi, retourne False pour sortir de la boucle du niveau

        return False

    def _handle_cd(self, cmd):
        """Gérer la commande cd en mettant à jour le dossier courant suivi."""
        parts = cmd.split(maxsplit=1)
        target = parts[1] if len(parts) > 1 else None

        new_path = self.sandbox.resolve_path(target, self.current_cwd)
        if new_path is None:
            if target and not os.path.isdir(
                os.path.normpath(os.path.join(self.current_cwd, target))
            ):
                renderer.error(f"  bash: cd: {target}: Aucun fichier ou dossier de ce type")
            else:
                renderer.error(
                    "  Une barrière invisible bloque ton chemin... "
                    "Tu ne peux pas quitter le serveur."
                )
        else:
            self.current_cwd = new_path

    def _execute_command(self, cmd):
        """Exécuter une commande shell dans le bac à sable."""
        env = os.environ.copy()
        env["HOME"] = self.sandbox.root
        # Empêcher la commande de sortir du bac à sable via HOME
        env["OLDPWD"] = self.current_cwd

        try:
            result = subprocess.run(
                ["bash", "-c", cmd],
                cwd=self.current_cwd,
                capture_output=True,
                text=True,
                timeout=10,
                env=env,
            )
            self.last_stdout = result.stdout
            if result.stdout:
                print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
            if result.stderr:
                print(result.stderr, end="" if result.stderr.endswith("\n") else "\n")
        except subprocess.TimeoutExpired:
            renderer.error("  Commande interrompue (limite de 10 s).")
            self.last_stdout = ""
        except Exception as e:
            renderer.error(f"  Erreur : {e}")
            self.last_stdout = ""

    def _print_help(self):
        """Afficher l'aide des méta-commandes."""
        print()
        renderer.box(
            "Commandes du jeu :\n"
            "  hint      - Obtenir un indice (coûte des points)\n"
            "  goal      - Afficher à nouveau l'énigme en cours\n"
            "  check     - Vérifier ta progression sur les objectifs\n"
            "  score     - Afficher ton score actuel\n"
            "  skip      - Passer ce niveau\n"
            "  help      - Afficher cette aide\n"
            "  quit      - Sauvegarder et quitter\n"
            "\n"
            "Utilise de vraies commandes du terminal pour résoudre les énigmes !\n"
            "  ls, cd, cat, touch, mkdir, rm, grep, find, ...",
            renderer.Color.BLUE,
        )
        print()
