#!/usr/bin/env python3
"""
Taylor Swift Song Picker

Aplicación con un disco de vinilo giratorio que recomienda
canciones de Taylor Swift al hacer click.

Uso:
    python main.py
"""

import sys
import os

# Agregar el directorio raíz al path para imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.app import TaylorDiscoApp


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    app = TaylorDiscoApp()
    app.run()


if __name__ == "__main__":
    main()
