"""
Clase para crear una ventana GUI
"""
import tkinter as tk
import ttkbootstrap as ttk
from typing import Dict

class VentanaPrincipal(ttk.Window):
    def __init__(self, config: Dict[str, str]) -> None:
        super().__init__ (themename= config['tema'])
        self.title(config['titulo'])
        self.geometry(config['geometria'] if config['geometria'] else '640x480')
        self.position_center()