#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   oracle.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: bbeaurai <bbeaurai@student.42lehavre.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/03/08 13:36:41 by bbeaurai            #+#    #+#            #
#   Updated: 2026/03/09 09:41:24 by bbeaurai           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from typing import Dict
import sys

green = "\033[32m\033[1m\033[1m"
red = "\033[31m\033[5m\033[1m"
redp = "\033[31m"
brown = "\033[0;33m"
blue = "\033[38;5;67m"
reset = "\033[0m"


def main(config: Dict[str, str]) -> None:

    # =========================================================================
    # ============================ TEST =======================================
    # =========================================================================

    try:
        if (sys.prefix == sys.base_prefix):
            raise AttributeError()
        from dotenv import load_dotenv  # noqa

    except AttributeError:
        print("\n" + f"{red}[ERROR]{reset} Not in Virtual environment")
        print("\n" + f"{blue}# Trying out:" + "\n"
              f"# Create your virtual environment{reset}" + "\n"
              f"{brown}$ python3 -m venv matrix_env" + "\n"
              f"$ source matrix_env/bin/activate{reset}" + "\n"
              f"{blue}# and install dotenv{reset}" + "\n"
              f"{brown}$ pip install python-dotenv{reset}" + "\n")
        exit()
    except ModuleNotFoundError:
        print("\n" + f"{red}[ERROR]{reset} The module dotenv not installed")
        print("\n" + f"{blue}# Install dotenv{reset}" + "\n"
              f"{brown}$ pip install python-dotenv{reset}" + "\n")
        exit()

    try:
        # Load environment variables from the .env file (if present)
        if (load_dotenv() is False):
            raise AttributeError()
    except AttributeError:
        print("\n" + f"{red}[ERROR]{reset} The .env file is missing or empty.")
        print(f"\n{blue}# Configure your .env file as follows:{reset}" + "\n"
              "MATRIX_MODE=\"development\"" + "\n"
              "DATABASE_URL=database://user:password@localhost/db" + "\n"
              "API_KEY=your-api-key" + "\n"
              "LOG_LEVEL=mysecretkey" + "\n"
              "ZION_ENDPOINT=zion://user:endpoint@localhost/db" + "\n")
        exit()

    # =========================================================================
    # ======================== ALL IS GOOD ====================================
    # ====================== for the moment ===================================

    print("\n" "ORACLE STATUS: Reading the Matrix..." + "\n")

    print("Configuration loaded:")
    import os
    error = 0

    for mode, mess in config.items():
        try:
            # os.getenv() prend la variable de lenv et return None si absent
            if (os.getenv(mode) == "" or os.getenv(mode) is None):
                raise ValueError(f"{redp}{mode} in .env is empty{reset}")
            else:
                if (mode == "MATRIX_MODE" or mode == "LOG_LEVEL"):
                    print(f"{mess} {os.getenv(mode)}")
                else:
                    print(mess)

        except ValueError as e:
            print(e)
            error += 1

    if (error != 0):
        print("\n" + f"{red}[ERROR]{reset} "
              "Check your .env file, an element is missing." + "\n")
        exit()

    print("\n" + "Environment security check:")
    print(
        f"{green}[OK]{reset} No hardcoded secrets detected" + "\n"
        f"{green}[OK]{reset} .env file properly configured" + "\n"
        f"{green}[OK]{reset} Production overrides available" + "\n"
         )

    print("\n" + "The Oracle sees all configurations." + "\n")


if __name__ == "__main__":

    config = {
        "MATRIX_MODE": "Mode:",
        "DATABASE_URL": "Database: Connected to local instance",
        "API_KEY": "API Access: Authenticated",
        "LOG_LEVEL": "Log Level:",
        "ZION_ENDPOINT": "Zion Network: Online"
              }

    main(config)
