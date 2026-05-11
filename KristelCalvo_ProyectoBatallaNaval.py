import random
import os
 
try:
    import matplotlib.pyplot as plt
    import numpy as np
    MATPLOTLIB_DISPONIBLE = True
except ImportError:
    MATPLOTLIB_DISPONIBLE = False
 
# -----------------------------------------------------------------------------
# CONSTANTES DEL JUEGO
# -----------------------------------------------------------------------------
 
FILAS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
COLUMNAS = list(range(1, 9))
 
# Símbolos del tablero
AGUA_DESCONOCIDA = '~'
IMPACTO = 'X'
AGUA_DISPARADA = 'O'
BARCO = 'B'
 
# Flota: (nombre, tamaño, cantidad)
FLOTA = [
    ('Destructor', 2, 1),
    ('Submarino', 3, 2),
    ('Acorazado', 4, 1),
]
 
# Estadísticas globales acumuladas
estadisticas = {
    'ganadas': 0,
    'perdidas': 0,
    'impactos': 0,
    'agua': 0,
}
 
 
# -----------------------------------------------------------------------------
# FUNCIONES DE TABLERO
# -----------------------------------------------------------------------------
 
def crear_tablero():
    """Crea y retorna un tablero vacío de 8x8 con agua desconocida (~)."""
    return [[AGUA_DESCONOCIDA for _ in range(8)] for _ in range(8)]
 
 
def mostrar_tablero(tablero, ocultar_barcos=False, titulo=''):
    """
    Muestra el tablero en pantalla con formato de cuadrícula.
    Si ocultar_barcos es True, no se muestran las 'B' (barcos no disparados).
    """
    if titulo:
        print(f'\n  === {titulo} ===')
    print('    1   2   3   4   5   6   7   8')
    print('  +---+---+---+---+---+---+---+---+')
    for i, fila_letra in enumerate(FILAS):
        celdas = []
        for j in range(8):
            valor = tablero[i][j]
            if ocultar_barcos and valor == BARCO:
                valor = AGUA_DESCONOCIDA
            celdas.append(f' {valor} ')
        print(f'{fila_letra} |' + '|'.join(celdas) + '|')
        print('  +---+---+---+---+---+---+---+---+')
 
 
def validar_posicion(tablero, fila, columna, tamanio, orientacion):
    """
    Valida si un barco puede colocarse en la posición y orientación indicadas.
    Retorna True si es válido, False si hay conflicto o se sale del tablero.
    """
    for k in range(tamanio):
        if orientacion == 'H':
            c = columna + k
            r = fila
        else:
            c = columna
            r = fila + k
 
        if r < 0 or r >= 8 or c < 0 or c >= 8:
            return False
        if tablero[r][c] == BARCO:
            return False
    return True