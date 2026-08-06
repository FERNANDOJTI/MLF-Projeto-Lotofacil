"""
Main entrypoint for the MLF-Projeto-Lotofacil project.
"""

import argparse

__version__ = "0.1.0"


def get_version():
    return __version__


def main():
    parser = argparse.ArgumentParser(description="MLF - Projeto Lotofacil CLI (esqueleto)")
    parser.add_argument("--version", action="store_true", help="Show package version")
    parser.add_argument("--data", type=str, help="Path to input data (CSV)")
    args = parser.parse_args()

    if args.version:
        print(get_version())
        return

    if args.data:
        print(f"Runner placeholder: would load data from {args.data}")
    else:
        print("Nenhuma ação especificada. Use --help para ver opções.")


if __name__ == "__main__":
    main()
