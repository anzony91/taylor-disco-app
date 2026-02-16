"""
Aplicación principal del disco de Taylor Swift.

Integra todos los componentes: disco giratorio, controles y display de canciones.
"""

import tkinter as tk
from typing import Optional

from src.disco import DiscoGiratorio
from src.controls import PanelControles
from src.canciones import obtener_recomendacion_formateada


class TaylorDiscoApp(tk.Tk):
    """
    Ventana principal de la aplicación.
    
    Muestra un disco de vinilo giratorio que recomienda canciones
    de Taylor Swift al hacer click.
    """
    
    # Configuración de la ventana
    TITULO = "🎵 Taylor Swift Song Picker"
    ANCHO = 500
    ALTO = 700
    COLOR_FONDO = "#2d1b4e"  # Púrpura oscuro
    
    def __init__(self):
        """Inicializa la aplicación."""
        super().__init__()
        
        self._configurar_ventana()
        self._crear_widgets()
        self._mostrar_mensaje_inicial()
    
    def _configurar_ventana(self) -> None:
        """Configura las propiedades de la ventana principal."""
        self.title(self.TITULO)
        self.geometry(f"{self.ANCHO}x{self.ALTO}")
        self.configure(bg=self.COLOR_FONDO)
        self.resizable(False, False)
        
        # Centrar ventana en pantalla
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.ANCHO) // 2
        y = (self.winfo_screenheight() - self.ALTO) // 2
        self.geometry(f"+{x}+{y}")
    
    def _crear_widgets(self) -> None:
        """Crea todos los widgets de la aplicación."""
        # Título decorativo
        self._crear_titulo()
        
        # Disco giratorio
        self._crear_disco()
        
        # Display de canción recomendada
        self._crear_display_cancion()
        
        # Panel de controles
        self._crear_controles()
        
        # Footer
        self._crear_footer()
    
    def _crear_titulo(self) -> None:
        """Crea el título de la aplicación."""
        titulo_frame = tk.Frame(self, bg=self.COLOR_FONDO)
        titulo_frame.pack(pady=(20, 10))
        
        # Título principal
        self.label_titulo = tk.Label(
            titulo_frame,
            text="✨ Taylor Swift ✨",
            font=("Georgia", 24, "bold"),
            bg=self.COLOR_FONDO,
            fg="#FFD700"  # Dorado
        )
        self.label_titulo.pack()
        
        # Subtítulo
        self.label_subtitulo = tk.Label(
            titulo_frame,
            text="Song Picker",
            font=("Georgia", 16, "italic"),
            bg=self.COLOR_FONDO,
            fg="#FFB6C1"  # Rosa
        )
        self.label_subtitulo.pack()
    
    def _crear_disco(self) -> None:
        """Crea el disco giratorio."""
        self.disco = DiscoGiratorio(
            self,
            size=350,
            on_click=self._on_disco_click
        )
        self.disco.pack(pady=20)
    
    def _crear_display_cancion(self) -> None:
        """Crea el área de display para la canción recomendada."""
        display_frame = tk.Frame(self, bg=self.COLOR_FONDO)
        display_frame.pack(pady=10, fill=tk.X, padx=30)
        
        # Marco decorativo
        self.cancion_frame = tk.Frame(
            display_frame,
            bg="#1a1a2e",
            highlightbackground="#FFD700",
            highlightthickness=2
        )
        self.cancion_frame.pack(fill=tk.X, ipady=15, ipadx=10)
        
        # Label para mostrar la canción
        self.label_cancion = tk.Label(
            self.cancion_frame,
            text="",
            font=("Segoe UI", 14),
            bg="#1a1a2e",
            fg="#E6E6FA",  # Lavanda
            justify=tk.CENTER,
            wraplength=400
        )
        self.label_cancion.pack()
    
    def _crear_controles(self) -> None:
        """Crea el panel de controles."""
        self.controles = PanelControles(
            self,
            on_pausa=self._on_pausa
        )
        self.controles.pack(pady=10)
    
    def _crear_footer(self) -> None:
        """Crea el footer de la aplicación."""
        footer = tk.Label(
            self,
            text="💜 Click en el disco para recibir una recomendación 💜",
            font=("Segoe UI", 10),
            bg=self.COLOR_FONDO,
            fg="#DDA0DD"
        )
        footer.pack(side=tk.BOTTOM, pady=10)
    
    def _mostrar_mensaje_inicial(self) -> None:
        """Muestra el mensaje inicial en el display."""
        self.label_cancion.configure(
            text="🎤 ¡Haz click en el disco!\n\n"
                 "Te recomendaré una canción de Taylor Swift"
        )
    
    def _on_disco_click(self) -> None:
        """Maneja el click en el disco."""
        if self.disco.esta_girando:
            # Obtener y mostrar recomendación
            recomendacion = obtener_recomendacion_formateada()
            self.label_cancion.configure(text=recomendacion)
            
            # Actualizar estado del botón de pausa
            self.controles.actualizar_boton_pausa(True)
        else:
            self.controles.actualizar_boton_pausa(False)
    
    def _on_pausa(self) -> None:
        """Maneja el click en el botón de pausa."""
        self.disco.toggle_giro()
        
        if self.disco.esta_girando:
            # Se reanudó - mostrar nueva recomendación
            recomendacion = obtener_recomendacion_formateada()
            self.label_cancion.configure(text=recomendacion)
            self.controles.actualizar_boton_pausa(True)
        else:
            self.controles.actualizar_boton_pausa(False)
    
    def run(self) -> None:
        """Ejecuta el loop principal de la aplicación."""
        self.mainloop()
