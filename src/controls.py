"""
Módulo de controles de la aplicación.

Implementa los botones de control: Pausa, Volumen+, Volumen-.
Los botones de volumen son decorativos (no tienen funcionalidad real).
"""

import tkinter as tk
from typing import Callable, Optional


class BotonControl(tk.Button):
    """
    Botón estilizado para los controles de la aplicación.
    
    Incluye efectos visuales al hacer hover y click.
    """
    
    def __init__(
        self,
        parent: tk.Widget,
        texto: str,
        color_fondo: str = "#FFB6C1",
        color_texto: str = "#1a1a2e",
        comando: Optional[Callable] = None,
        **kwargs
    ):
        """
        Inicializa el botón de control.
        
        Args:
            parent: Widget padre
            texto: Texto o emoji a mostrar
            color_fondo: Color de fondo del botón
            color_texto: Color del texto
            comando: Función a ejecutar al hacer click
        """
        self.color_fondo = color_fondo
        self.color_hover = self._lighten_color(color_fondo)
        self.color_click = self._darken_color(color_fondo)
        
        super().__init__(
            parent,
            text=texto,
            font=("Segoe UI Emoji", 20),
            bg=color_fondo,
            fg=color_texto,
            activebackground=self.color_click,
            activeforeground=color_texto,
            relief=tk.FLAT,
            cursor="hand2",
            width=4,
            height=2,
            command=comando,
            **kwargs
        )
        
        # Efectos hover
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
    
    def _on_enter(self, event: tk.Event) -> None:
        """Efecto al pasar el mouse por encima."""
        self.configure(bg=self.color_hover)
    
    def _on_leave(self, event: tk.Event) -> None:
        """Efecto al salir el mouse."""
        self.configure(bg=self.color_fondo)
    
    def _lighten_color(self, color: str) -> str:
        """Aclara un color hex."""
        # Convertir hex a RGB
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        
        # Aclarar
        factor = 1.2
        r = min(255, int(r * factor))
        g = min(255, int(g * factor))
        b = min(255, int(b * factor))
        
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def _darken_color(self, color: str) -> str:
        """Oscurece un color hex."""
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        
        factor = 0.8
        r = int(r * factor)
        g = int(g * factor)
        b = int(b * factor)
        
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def flash(self) -> None:
        """Efecto visual de 'flash' al presionar."""
        color_original = self.color_fondo
        self.configure(bg="#FFFFFF")
        self.after(100, lambda: self.configure(bg=color_original))


class PanelControles(tk.Frame):
    """
    Panel con los controles de reproducción.
    
    Contiene:
    - Botón de Pausa
    - Botón de Volumen +
    - Botón de Volumen -
    """
    
    COLOR_FONDO = "#2d1b4e"  # Púrpura oscuro
    
    def __init__(
        self,
        parent: tk.Widget,
        on_pausa: Optional[Callable] = None,
        **kwargs
    ):
        """
        Inicializa el panel de controles.
        
        Args:
            parent: Widget padre
            on_pausa: Callback para el botón de pausa
        """
        super().__init__(parent, bg=self.COLOR_FONDO, **kwargs)
        
        self.on_pausa = on_pausa
        self._crear_controles()
    
    def _crear_controles(self) -> None:
        """Crea los botones de control."""
        # Frame contenedor para centrar los botones
        container = tk.Frame(self, bg=self.COLOR_FONDO)
        container.pack(pady=20)
        
        # Botón Volumen -
        self.btn_vol_menos = BotonControl(
            container,
            texto="🔉",
            color_fondo="#DDA0DD",  # Ciruela
            comando=self._on_volumen_menos
        )
        self.btn_vol_menos.pack(side=tk.LEFT, padx=10)
        
        # Botón Pausa
        self.btn_pausa = BotonControl(
            container,
            texto="⏸️",
            color_fondo="#FFD700",  # Dorado
            comando=self._on_pausa_click
        )
        self.btn_pausa.pack(side=tk.LEFT, padx=10)
        
        # Botón Volumen +
        self.btn_vol_mas = BotonControl(
            container,
            texto="🔊",
            color_fondo="#FFB6C1",  # Rosa
            comando=self._on_volumen_mas
        )
        self.btn_vol_mas.pack(side=tk.LEFT, padx=10)
        
        # Label de volumen (decorativo)
        self.volumen_label = tk.Label(
            self,
            text="🎚️ Volumen: 75%",
            font=("Segoe UI", 12),
            bg=self.COLOR_FONDO,
            fg="#E6E6FA"  # Lavanda
        )
        self.volumen_label.pack(pady=(10, 0))
    
    def _on_pausa_click(self) -> None:
        """Maneja el click en el botón de pausa."""
        self.btn_pausa.flash()
        if self.on_pausa:
            self.on_pausa()
    
    def _on_volumen_mas(self) -> None:
        """Maneja el click en volumen+ (solo visual)."""
        self.btn_vol_mas.flash()
        # Simular cambio de volumen (solo visual)
        self._simular_volumen(+5)
    
    def _on_volumen_menos(self) -> None:
        """Maneja el click en volumen- (solo visual)."""
        self.btn_vol_menos.flash()
        # Simular cambio de volumen (solo visual)
        self._simular_volumen(-5)
    
    def _simular_volumen(self, cambio: int) -> None:
        """
        Simula un cambio de volumen (solo actualiza el label).
        
        Args:
            cambio: Cantidad a cambiar (+5 o -5)
        """
        # Extraer valor actual del label
        texto_actual = self.volumen_label.cget("text")
        try:
            valor_actual = int(texto_actual.split(": ")[1].replace("%", ""))
        except (IndexError, ValueError):
            valor_actual = 75
        
        # Calcular nuevo valor (limitado entre 0 y 100)
        nuevo_valor = max(0, min(100, valor_actual + cambio))
        
        # Actualizar label
        self.volumen_label.configure(text=f"🎚️ Volumen: {nuevo_valor}%")
    
    def actualizar_boton_pausa(self, esta_reproduciendo: bool) -> None:
        """
        Actualiza el icono del botón de pausa.
        
        Args:
            esta_reproduciendo: True si está reproduciendo, False si está pausado
        """
        if esta_reproduciendo:
            self.btn_pausa.configure(text="⏸️")
        else:
            self.btn_pausa.configure(text="▶️")
