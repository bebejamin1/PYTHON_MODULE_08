#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   loading.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: bbeaurai <bbeaurai@student.42lehavre.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/07 11:26:26 by bbeaurai            #+#    #+#            #
#   Updated: 2026/03/09 09:44:35 by bbeaurai           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import Dict

import importlib

green = "\033[32m\033[1m\033[1m"
red = "\033[31m\033[5m\033[1m"
brown = "\033[0;33m"
blue = "\033[38;5;67m"
reset = "\033[0m"


def main(packages: Dict[str, str]) -> None:

    print("\n" + "LOADING STATUS: Loading programs..." + "\n")
    error = 0

    print("Checking dependencies:")

    for package, message in packages.items():
        try:
            # importlib peut import un module avec une string
            pack = importlib.import_module(package)
            version = getattr(pack, "__version__", "version_not_found")
            print(f"{green}[OK]{reset} {package} ({version}) - {message}")

        except (AttributeError, ImportError, TypeError,
                NameError, ModuleNotFoundError):
            error += 1
            print(f"{red}[ERROR]{reset} The package '{package}' "
                  "is not installed")

    if (error == 0):
        try:
            import requests  # noqa
            import pandas
            import matplotlib  # noqa
            import matplotlib.pyplot as matpy
            import numpy
            print("\n" + "Analyzing Matrix data...")
            print("Processing 100 data points...")
            # sous module de numpy pour generer des nombre aleatoire
            raw_data = numpy.random.randn(100)  # array[100 nombres]
            # raw_data = numpy.random.randn(1000)  # array[1000 nombres]
            # utilise raw_data qui detient les 1000nbr
            # dataframe() cree une données tabulaires
            df = pandas.DataFrame(raw_data, columns=['Matrix_Value'])

            print("Generating visualization...")
            matpy.figure(figsize=(15, 7))
            # genere le graphique
            matpy.plot(df['Matrix_Value'])
            # ajoute le titre, abscisses, ordonnees du graphique
            matpy.title("Matrix Analysis")
            matpy.xlabel("TIME", fontsize=12)
            matpy.ylabel("SUCCES", fontsize=12)
            # affiche le tableau dans le terminal
            print("\n", df.describe())

            print("\n" + "Analysis complete!")
            # sauvegarde le graphique en png
            matpy.savefig("matrix_analysis.png")
            print("Results saved to: matrix_analysis.png")

        except (AttributeError, ImportError, NameError) as e:
            print("\n" + f"{red}[ERROR]{reset}", e)

    else:
        print("\n" + f"{blue}# Try with:" + "\n"
              f"# Create your virtual environment{reset}" + "\n"
              f"{brown}$ python3 -m venv matrix_env" + "\n"
              f"$ source matrix_env/bin/activate{reset}" + "\n"
              f"{blue}# And have fun with your tests!{reset}" + "\n"
              f"{brown}$ pip install -r requirements.txt{reset}" + "\n"
              f"{blue}# or{reset}" + "\n"
              f"{brown}$ pip install poetry" + "\n"
              f"$ poetry install{reset}")


if __name__ == "__main__":
    packages: Dict[str, str] = {
        "pandas": "Data manipulation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready"
                               }
    main(packages)
