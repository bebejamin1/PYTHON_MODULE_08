#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   construct.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: bbeaurai <bbeaurai@student.42lehavre.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/06 10:34:09 by bbeaurai            #+#    #+#            #
#   Updated: 2026/03/09 10:13:27 by bbeaurai           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import List

import sys

green = "\033[32m\033[1m\033[1m"
red = "\033[31m\033[5m\033[1m"
brown = "\033[0;33m"
blue = "\033[38;5;67m"
reset = "\033[0m"


# méthode pour vérifier si mon système se trouve dans un environnement virtuel
def test_if_envir() -> bool:
    try:
        # sys.prefix repertoire specifique au site ou les fichiers PY sont dl
        # sys.base_prefix pareil que prefix, mais fait ref au dl PY de base
        return (sys.prefix != sys.base_prefix)
    except (ImportError, NameError, AttributeError) as e:
        print("Error: ", e)
        return


def main() -> None:
    test: bool = test_if_envir()
    try:
        # Si test_if_envir() renvoie False, nous ne sommes pas dans un EnVir.
        if (test is False):
            print("MATRIX STATUS: You're still plugged in" + "\n")
            # Chemin absolu vers le fichier exécutable de l'interpréteur Python
            print("Current Python:", sys.executable)
            print("Virtual Environment: None detected" + "\n")

            print(f"{red}WARNING:{reset} You're in the global environment!")
            print("The machines can see everything you install" + "\n")
            print(f"{brown}# To enter the construc, run:{reset}" + "\n"
                  f"{blue}$ python3 -m venv matrix_env" + "\n"
                  f"$ source matrix_env/bin/activate {brown}# On Unix\n"
                  f"{reset}(matrix_env) ➜   " + "\n"
                  f"{brown}# Scripts" + "\n"
                  f"{blue}$ activate {brown}# On Windows{reset}")
            print("\n" + "Then run this program again.")

        elif (test is True):
            import os
            import site
            print("MATRIX STATUS: Welcome to the construct" + "\n")
            # Chemin absolu vers le fichier exécutable de l'interpréteur Python
            print("Current Python:", sys.executable)
            # la dernière partie d'un chemin de fichier
            print("Virtual Environment:", os.path.basename(sys.prefix))
            # repertoire specifique au site ou les fichiers PY sont dl
            print("Environment Path:", sys.prefix + "\n")

            print("SUCCESS: You're in an isolated environment!")
            print("Safe to install packages without affecting "
                  "the global system." + "\n")

            # affiche la liste de tous les paquets installés pour PY
            location: List[str] = site.getsitepackages()
            print("Package installation path:")
            # location[0] correspond au site-packages
            print(location[0])

        else:
            raise AttributeError("test_if_envir() does not "
                                 "return a Boolean value")
    except (AttributeError, TypeError, ImportError, NameError) as e:
        print("Error:", e)
        return


if __name__ == "__main__":
    main()
