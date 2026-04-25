'''
Programa para descargar videos de youtube - GUI
'''

import os
import threading
from paquete.windows import VentanaPrincipal
from paquete.widgets import crear_widgets

def main() -> None:
    config = {
        'tema': 'superhero',
        'titulo': 'Aplicacion para descargar videos desde YouTube',
        'geometria': '',
    }
    win = VentanaPrincipal(config)
    crear_widgets(win)
    win.mainloop()

if __name__ == '__main__':
    main()