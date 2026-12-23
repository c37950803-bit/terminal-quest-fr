import os
import shutil


def enable_windows_ansi():
    """Active les codes couleur ANSI dans la console Windows (cmd/PowerShell)."""
    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            for handle_id in (-11, -12):  # sortie standard et erreur standard
                handle = kernel32.GetStdHandle(handle_id)
                mode = ctypes.c_ulong()
                if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                    kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        except Exception:
            pass


enable_windows_ansi()


# Codes de couleur ANSI
class Color:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"

    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"


def get_terminal_width():
    return shutil.get_terminal_size((80, 24)).columns


def colorize(text, color):
    return f"{color}{text}{Color.RESET}"


def bold(text):
    return colorize(text, Color.BOLD)


def narrative(text):
    """Affiche un texte narratif en vert."""
    print(colorize(text, Color.GREEN))


def riddle(text):
    """Affiche une énigme en jaune italique."""
    print(colorize(text, Color.YELLOW + Color.ITALIC))


def hint_text(text):
    """Affiche un indice en cyan."""
    print(colorize(text, Color.CYAN))


def error(text):
    """Affiche un message d'erreur en rouge."""
    print(colorize(text, Color.RED))


def success(text):
    """Affiche un message de réussite en vert gras."""
    print(colorize(text, Color.BOLD + Color.GREEN))


def info(text):
    """Affiche une information en bleu."""
    print(colorize(text, Color.BLUE))


def dim(text):
    """Affiche un texte atténué."""
    print(colorize(text, Color.DIM))


def box(text, color=Color.CYAN):
    """Dessine un cadre autour d'un texte."""
    width = get_terminal_width() - 2
    lines = text.split("\n")
    max_len = min(max(len(line) for line in lines), width - 4)

    top = f"╔{'═' * (max_len + 2)}╗"
    bottom = f"╚{'═' * (max_len + 2)}╝"

    print(colorize(top, color))
    for line in lines:
        padded = line.ljust(max_len)
        print(colorize(f"║ {padded} ║", color))
    print(colorize(bottom, color))


def header(text):
    """Affiche un titre centré."""
    width = get_terminal_width()
    padded = f" {text} "
    centered = padded.center(width, "━")
    print(colorize(centered, Color.BOLD + Color.MAGENTA))


def separator():
    """Affiche un séparateur horizontal."""
    width = get_terminal_width()
    print(colorize("─" * width, Color.DIM))


def clear_screen():
    """Efface l'écran du terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def print_title():
    """Affiche l'écran de titre du jeu."""
    clear_screen()
    title = r"""
  ╔════════════════════════════════════════════════════════╗
  ║                                                        ║
  ║   _____ _____ ____  __  __ ___ _   _    _    _         ║
  ║  |_   _| ____|  _ \|  \/  |_ _| \ | |  / \  | |       ║
  ║    | | |  _| | |_) | |\/| || ||  \| | / _ \ | |       ║
  ║    | | | |___|  _ <| |  | || || |\  |/ ___ \| |___    ║
  ║    |_| |_____|_| \_\_|  |_|___|_| \_/_/   \_\_____|   ║
  ║                                                        ║
  ║              ___  _   _ _____ ____ _____               ║
  ║             / _ \| | | | ____/ ___|_   _|              ║
  ║            | | | | | | |  _| \___ \ | |                ║
  ║            | |_| | |_| | |___ ___) || |                ║
  ║             \__\_\\___/|_____|____/ |_|                ║
  ║                                                        ║
  ║            ~ Le Serveur Perdu ~                       ║
  ║                                                        ║
  ╚════════════════════════════════════════════════════════╝
"""
    print(colorize(title, Color.CYAN + Color.BOLD))
    narrative(
        "  Tu es un jeune administrateur système qui a découvert un ancien\n"
        "  serveur oublié dans le sous-sol de son entreprise.\n"
        "  Le serveur contient des secrets chiffrés laissés par\n"
        "  un hacker légendaire. Utilise tes talents du terminal pour les percer.\n"
    )


def print_chapter_intro(chapter_num, chapter_title):
    """Affiche l'écran de transition entre chapitres."""
    separator()
    print()
    header(f"CHAPITRE {chapter_num}")
    print()
    box(chapter_title, Color.MAGENTA)
    print()
    separator()


def print_level_intro(level_id, title, narrative_text, riddle_text):
    """Affiche l'introduction d'un niveau."""
    print()
    header(f"Niveau {level_id} : {title}")
    print()
    narrative(narrative_text)
    print()
    box(riddle_text, Color.YELLOW)
    print()


def print_score_bar(level_id, score, hints_used, hints_total):
    """Affiche une barre d'état compacte."""
    hints_remaining = hints_total - hints_used
    bar = (
        f"{colorize('Niveau :', Color.DIM)} {colorize(level_id, Color.WHITE + Color.BOLD)}  "
        f"{colorize('Score :', Color.DIM)} {colorize(str(score), Color.YELLOW + Color.BOLD)}  "
        f"{colorize('Indices :', Color.DIM)} {colorize(str(hints_remaining), Color.CYAN + Color.BOLD)}/{hints_total}"
    )
    print(bar)
    separator()


def print_completion(level_title, points_earned, bonus_text=None):
    """Affiche le message de fin de niveau."""
    print()
    success("  ✓ NIVEAU TERMINÉ !")
    print()
    box(f"  {level_title}\n  Points gagnés : {points_earned}" +
        (f"\n  {bonus_text}" if bonus_text else ""), Color.GREEN)
    print()


def print_game_over(total_score, levels_completed, total_levels):
    """Affiche l'écran de fin de jeu."""
    clear_screen()
    print()
    header("FÉLICITATIONS !")
    print()
    box(
        f"Tu as conquis Le Serveur Perdu !\n\n"
        f"  Niveaux terminés : {levels_completed}/{total_levels}\n"
        f"  Score final : {total_score}\n\n"
        f"  Les secrets du hacker légendaire sont à toi.\n"
        f"  Tu es maintenant un Maître du Terminal.",
        Color.YELLOW
    )
    print()


def prompt_string(rel_path):
    """Génère la chaîne d'invite du jeu."""
    return f"{colorize('[Terminal Quest]', Color.MAGENTA)} {colorize('~' + rel_path, Color.BLUE + Color.BOLD)} $ "
