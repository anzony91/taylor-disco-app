"""
Módulo de canciones de Taylor Swift.

Contiene la lista de canciones y la lógica para obtener recomendaciones aleatorias.
"""

import random
from typing import Tuple

# Lista de éxitos de Taylor Swift con su álbum
CANCIONES_TAYLOR_SWIFT: list[Tuple[str, str]] = [
    # Lover (2019)
    ("Cruel Summer", "Lover"),
    ("Lover", "Lover"),
    ("The Man", "Lover"),
    
    # Folklore (2020)
    ("Cardigan", "Folklore"),
    ("August", "Folklore"),
    ("Betty", "Folklore"),
    ("Exile (ft. Bon Iver)", "Folklore"),
    
    # Evermore (2020)
    ("Willow", "Evermore"),
    ("Champagne Problems", "Evermore"),
    
    # Midnights (2022)
    ("Anti-Hero", "Midnights"),
    ("Lavender Haze", "Midnights"),
    ("Midnight Rain", "Midnights"),
    ("Bejeweled", "Midnights"),
    
    # 1989 (2014)
    ("Shake It Off", "1989"),
    ("Blank Space", "1989"),
    ("Style", "1989"),
    ("Bad Blood", "1989"),
    ("Wildest Dreams", "1989"),
    
    # Red (2012)
    ("All Too Well", "Red"),
    ("I Knew You Were Trouble", "Red"),
    ("We Are Never Getting Back Together", "Red"),
    ("22", "Red"),
    
    # Fearless (2008)
    ("Love Story", "Fearless"),
    ("You Belong With Me", "Fearless"),
    ("Fifteen", "Fearless"),
    
    # Speak Now (2010)
    ("Mine", "Speak Now"),
    ("Back to December", "Speak Now"),
    ("Enchanted", "Speak Now"),
    
    # Reputation (2017)
    ("Look What You Made Me Do", "Reputation"),
    ("Delicate", "Reputation"),
    ("...Ready For It?", "Reputation"),
    
    # The Tortured Poets Department (2024)
    ("Fortnight (ft. Post Malone)", "TTPD"),
    ("Down Bad", "TTPD"),
    ("I Can Do It With a Broken Heart", "TTPD"),
]


def obtener_recomendacion() -> Tuple[str, str]:
    """
    Obtiene una canción aleatoria de Taylor Swift.
    
    Returns:
        Tuple con (nombre_cancion, nombre_album)
    
    Example:
        >>> cancion, album = obtener_recomendacion()
        >>> print(f"Escucha: {cancion} del álbum {album}")
    """
    return random.choice(CANCIONES_TAYLOR_SWIFT)


def obtener_recomendacion_formateada() -> str:
    """
    Obtiene una recomendación formateada lista para mostrar.
    
    Returns:
        String con formato "🎵 Canción - Álbum"
    """
    cancion, album = obtener_recomendacion()
    return f"🎵 {cancion}\n📀 {album}"
