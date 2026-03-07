#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   loading.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: bbeaurai <bbeaurai@student.42lehavre.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/07 11:26:26 by bbeaurai            #+#    #+#            #
#   Updated: 2026/03/07 15:00:24 by bbeaurai           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import Dict

import importlib

green = "\033[32m\033[1m"
red = "\033[31m\033[1m"
reset = "\033[0m"

# test pour savoir si les modules sont installer
try:
    import requests  # noqa
    import pandas
    import matplotlib  # noqa
    import matplotlib.pyplot as matpy
    import numpy
except ImportError:
    print(f"{red}[ERROR]{reset} Import problem not installed")
    print("install with" + "\n"
          "pip install -r requirements.txt")


def main(packages: Dict[str, str]) -> None:

    print("\n" + "LOADING STATUS: Loading programs..." + "\n")

    print("Checking dependencies:")
    for package, message in packages.items():
        try:
            # importlib peut import un module avec une string
            pack = importlib.import_module(package)
            version = getattr(pack, "__version__", "notfound")
            print(f"{green}[OK]{reset} {package} ({version}) - {message}")

        except (AttributeError, ImportError, TypeError,
                NameError, ModuleNotFoundError) as e:
            print(f"{red}[ERROR]{reset}", e)

    try:
        print("\n" + "Analyzing Matrix data...")
        print("Processing 1000 data points...")
        # sous module de numpy pour generer des nombre aleatoire
        raw_data = numpy.random.randn(1000)  # array[1000 nombres]
        # utilise raw_data qui detient les 1000nbr
        # dataframe() cree une données tabulaires
        df = pandas.DataFrame(raw_data, columns=['Matrix_Value'])

        print("Generating visualization...")
        # genere le graphique
        matpy.plot(df['Matrix_Value'])
        # ajoute le titre du graphique
        matpy.title("Matrix Analysis")
        # sauvegarde le graphique en png
        matpy.savefig("matrix_analysis.png")
        # affiche le tableau dans le terminal
        print("\n", df.describe())

        print("\n" + "Analysis complete!")
        print("Results saved to: matrix_analysis.png")

    except (AttributeError, ImportError, NameError) as e:
        print(f"{red}[ERROR]{reset}", e)


if __name__ == "__main__":
    packages = {
        "pandas": "Data manipulation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready"
               }
    main(packages)
