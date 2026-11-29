# TokenTypes.py
# Catálogo de tipos de token del analizador léxico.
# Autor: Manuel Valentín Canales García

from enum import Enum, auto


class TokenType(Enum):
    # --- Literales e identificadores ---
    NUMERO = auto()
    CADENA = auto()
    BOOLEANO = auto()
    ID = auto()
    COLOR = auto()
    DIRECCION = auto()
    SENTENCIA = auto()          # instrucciones de la tortuga (avanzar, derecha, ...)

    # --- Palabras clave de control ---
    SI = auto()
    SINO = auto()
    ENTONCES = auto()
    MIENTRAS = auto()
    PARA = auto()
    REPETIR = auto()
    FUNCION = auto()

    # --- Palabras clave de cierre ---
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()

    # --- Operadores aritméticos ---
    SUMA = auto()               # +
    RESTA = auto()              # -
    MULTIPLICACION = auto()     # *
    DIVISION = auto()           # /
    MODULO = auto()             # %

    # --- Operadores de comparación ---
    IGUAL = auto()              # ==
    DIFERENTE = auto()          # !=
    MENOR = auto()              # <
    MAYOR = auto()              # >
    MENOR_IGUAL = auto()        # <=
    MAYOR_IGUAL = auto()        # >=

    # --- Operadores lógicos ---
    AND = auto()                # y
    OR = auto()                 # o
    NOT = auto()                # !

    # --- Asignación ---
    ASIGNACION = auto()         # =

    # --- Símbolos de agrupación ---
    PAREN_IZQ = auto()          # (
    PAREN_DER = auto()          # )
    LLAVE_IZQ = auto()          # {
    LLAVE_DER = auto()          # }
    CORCHETE_IZQ = auto()       # [
    CORCHETE_DER = auto()       # ]

    # --- Símbolos delimitadores ---
    COMA = auto()               # ,
    PUNTO = auto()              # .
    PUNTO_COMA = auto()         # ;
    DOS_PUNTOS = auto()         # :

    # --- Otros ---
    PREGUNTA = auto()           # ?
    AMPERSAND = auto()          # &
    NUEVA_LINEA = auto()
    COMENTARIO = auto()
    EOF = auto()
