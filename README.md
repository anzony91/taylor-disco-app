# 🎵 Taylor Swift Song Picker

Una aplicación de escritorio con un disco de vinilo giratorio que recomienda canciones de Taylor Swift.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)

## ✨ Características

- **Disco giratorio animado** con colores estilo Taylor Swift (rosas, lavandas, dorados)
- **Recomendaciones aleatorias** de canciones de todos los álbumes
- **Controles de reproducción**:
  - ▶️ Play/Pause en el centro del disco
  - ⏸️ Botón de pausa externo
  - 🔊 Botón de volumen+ (decorativo)
  - 🔉 Botón de volumen- (decorativo)
- **Interfaz elegante** con tema púrpura/dorado

## 🚀 Instalación

### Requisitos
- Python 3.8 o superior
- Tkinter (incluido en Python por defecto)

### Pasos

1. **Navega a la carpeta del proyecto:**
   ```bash
   cd taylor_disco_app
   ```

2. **Ejecuta la aplicación:**
   ```bash
   python main.py
   ```

## 🎮 Uso

1. **Iniciar el disco**: Haz click en el centro del disco (donde dice "TS")
2. **Ver recomendación**: Al girar el disco, aparece una canción recomendada
3. **Pausar**: Click de nuevo en el centro o en el botón ⏸️
4. **Cambiar canción**: Cada vez que inicias/pausas, obtienes una nueva recomendación

## 📁 Estructura del Proyecto

```
taylor_disco_app/
├── main.py              # Punto de entrada
├── requirements.txt     # Dependencias
├── README.md           # Este archivo
└── src/
    ├── __init__.py
    ├── app.py          # Ventana principal
    ├── disco.py        # Disco giratorio animado
    ├── controls.py     # Botones de control
    └── canciones.py    # Lista de canciones
```

## 🎶 Canciones incluidas

La aplicación incluye canciones de todos los álbumes de Taylor Swift:

| Álbum | Año | Canciones incluidas |
|-------|-----|---------------------|
| Fearless | 2008 | Love Story, You Belong With Me, Fifteen |
| Speak Now | 2010 | Mine, Back to December, Enchanted |
| Red | 2012 | All Too Well, 22, I Knew You Were Trouble |
| 1989 | 2014 | Shake It Off, Blank Space, Style, Wildest Dreams |
| Reputation | 2017 | Look What You Made Me Do, Delicate |
| Lover | 2019 | Cruel Summer, Lover, The Man |
| Folklore | 2020 | Cardigan, August, Betty, Exile |
| Evermore | 2020 | Willow, Champagne Problems |
| Midnights | 2022 | Anti-Hero, Lavender Haze, Bejeweled |
| TTPD | 2024 | Fortnight, Down Bad, I Can Do It With a Broken Heart |

## 🎨 Paleta de colores

La app usa colores inspirados en las eras de Taylor Swift:

- 💗 **Rosa** (#FFB6C1) - Lover
- 💜 **Púrpura** (#DDA0DD) - Speak Now
- 💫 **Lavanda** (#E6E6FA) - Midnights
- ✨ **Dorado** (#FFD700) - Fearless

## 📝 Notas

- Los botones de volumen son **decorativos** - no reproducen audio real
- La aplicación es solo para fines de entretenimiento
- ¡Disfruta descubriendo (o redescubriendo) canciones de Taylor Swift!

---

*Hecho con 💜 para Swifties*
