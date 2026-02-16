"""
Módulo del disco giratorio animado.

Implementa un Canvas de Tkinter con un disco de vinilo estilo Taylor Swift
que puede girar con animación.
"""

import tkinter as tk
import math
from typing import Callable, Optional


class DiscoGiratorio(tk.Canvas):
    """
    Canvas que muestra un disco de vinilo animado estilo Taylor Swift.
    
    Attributes:
        esta_girando: Boolean indicando si el disco está en movimiento
        angulo: Ángulo actual de rotación en grados
        on_click: Callback que se ejecuta al hacer click en el centro
    """
    
    # Colores estilo Taylor Swift (pasteles y dorados)
    COLORES_DISCO = [
        "#FFB6C1",  # Rosa claro (Lover)
        "#DDA0DD",  # Ciruela (Speak Now)
        "#E6E6FA",  # Lavanda (Midnights)
        "#FFD700",  # Dorado (Fearless)
        "#FF8C00",  # Naranja
        "#000000",  # Negro
        "#DA70D6",  # Orquídea
        "#EE82EE",  # Violeta
    ]
    
    COLOR_CENTRO = "#1a1a2e"  # Centro oscuro del disco
    COLOR_LABEL = "#FFD700"   # Dorado para el label central
    COLOR_SURCOS = "#333333"  # Surcos oscuros
    
    def __init__(
        self, 
        parent: tk.Widget, 
        size: int = 350,
        on_click: Optional[Callable] = None,
        **kwargs
    ):
        """
        Inicializa el disco giratorio.
        
        Args:
            parent: Widget padre
            size: Tamaño del canvas (ancho y alto)
            on_click: Función a llamar cuando se hace click en el centro
        """
        super().__init__(
            parent, 
            width=size, 
            height=size, 
            bg="#2d1b4e",  # Fondo púrpura oscuro
            highlightthickness=0,
            **kwargs
        )
        
        self.size = size
        self.centro = size // 2
        self.radio = (size // 2) - 20
        self.on_click = on_click
        
        self.angulo = 0.0
        self._girando = False
        self._velocidad = 3  # Grados por frame
        self._animation_id: Optional[str] = None
        
        self._dibujar_disco()
        self._crear_boton_central()
        
        # Bind click en todo el canvas
        self.bind("<Button-1>", self._handle_click)
    
    @property
    def esta_girando(self) -> bool:
        """Retorna True si el disco está girando."""
        return self._girando
    
    def _dibujar_disco(self) -> None:
        """Dibuja el disco con sus secciones de colores y surcos."""
        self.delete("disco")  # Limpiar disco anterior
        
        num_secciones = len(self.COLORES_DISCO)
        angulo_seccion = 360 / num_secciones
        
        # Dibujar secciones de colores (como un pie chart)
        for i, color in enumerate(self.COLORES_DISCO):
            start = self.angulo + (i * angulo_seccion)
            self._dibujar_seccion(start, angulo_seccion, color)
        
        # Dibujar surcos concéntricos
        self._dibujar_surcos()
        
        # Borde exterior
        self.create_oval(
            self.centro - self.radio,
            self.centro - self.radio,
            self.centro + self.radio,
            self.centro + self.radio,
            outline="#FFD700",
            width=3,
            tags="disco"
        )
    
    def _dibujar_seccion(self, start: float, extent: float, color: str) -> None:
        """Dibuja una sección del disco (porción de pastel)."""
        self.create_arc(
            self.centro - self.radio,
            self.centro - self.radio,
            self.centro + self.radio,
            self.centro + self.radio,
            start=start,
            extent=extent,
            fill=color,
            outline=color,
            tags="disco"
        )
    
    def _dibujar_surcos(self) -> None:
        """Dibuja los surcos concéntricos del vinilo."""
        # Surcos desde el borde hacia el centro
        for r in range(self.radio - 10, 60, -15):
            self.create_oval(
                self.centro - r,
                self.centro - r,
                self.centro + r,
                self.centro + r,
                outline=self.COLOR_SURCOS,
                width=1,
                tags="disco"
            )
    
    def _crear_boton_central(self) -> None:
        """Crea el círculo central con el símbolo de play."""
        radio_centro = 50
        
        # Círculo central (label del disco)
        self.create_oval(
            self.centro - radio_centro,
            self.centro - radio_centro,
            self.centro + radio_centro,
            self.centro + radio_centro,
            fill=self.COLOR_CENTRO,
            outline=self.COLOR_LABEL,
            width=3,
            tags="centro"
        )
        
        # Texto "TS" en el centro
        self.create_text(
            self.centro,
            self.centro - 15,
            text="TS",
            font=("Georgia", 18, "bold"),
            fill=self.COLOR_LABEL,
            tags="centro"
        )
        
        # Símbolo de play ▶
        self._dibujar_play_symbol()
    
    def _dibujar_play_symbol(self) -> None:
        """Dibuja el símbolo de play/pause en el centro."""
        self.delete("play_symbol")
        
        if self._girando:
            # Símbolo de pausa ⏸
            self.create_rectangle(
                self.centro - 12, self.centro + 5,
                self.centro - 4, self.centro + 25,
                fill=self.COLOR_LABEL,
                outline=self.COLOR_LABEL,
                tags="play_symbol"
            )
            self.create_rectangle(
                self.centro + 4, self.centro + 5,
                self.centro + 12, self.centro + 25,
                fill=self.COLOR_LABEL,
                outline=self.COLOR_LABEL,
                tags="play_symbol"
            )
        else:
            # Símbolo de play ▶
            points = [
                self.centro - 10, self.centro + 5,
                self.centro - 10, self.centro + 30,
                self.centro + 15, self.centro + 17.5
            ]
            self.create_polygon(
                points,
                fill=self.COLOR_LABEL,
                outline=self.COLOR_LABEL,
                tags="play_symbol"
            )
    
    def _handle_click(self, event: tk.Event) -> None:
        """Maneja el click en el canvas."""
        # Verificar si el click fue en el área central
        distancia = math.sqrt(
            (event.x - self.centro) ** 2 + 
            (event.y - self.centro) ** 2
        )
        
        if distancia <= 50:  # Radio del centro
            self.toggle_giro()
            if self.on_click:
                self.on_click()
    
    def toggle_giro(self) -> None:
        """Alterna entre girar y pausar el disco."""
        if self._girando:
            self.pausar()
        else:
            self.iniciar_giro()
    
    def iniciar_giro(self) -> None:
        """Inicia la animación de giro del disco."""
        if not self._girando:
            self._girando = True
            self._dibujar_play_symbol()
            self._animar()
    
    def pausar(self) -> None:
        """Pausa la animación del disco."""
        self._girando = False
        if self._animation_id:
            self.after_cancel(self._animation_id)
            self._animation_id = None
        self._dibujar_play_symbol()
    
    def _animar(self) -> None:
        """Loop de animación del disco."""
        if self._girando:
            self.angulo = (self.angulo + self._velocidad) % 360
            self._dibujar_disco()
            self._crear_boton_central()
            self._animation_id = self.after(50, self._animar)
