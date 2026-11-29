# Token.py
# Clase Token: representa un elemento léxico y trae métodos auxiliares
# de validación (cada uno hace una sola cosa y es independiente de los demás).
# Autor: Manuel Valentín Canales García

from typing import Any

from TokenTypes import TokenType


class Token:
    # ------------------------------------------------------------------
    # Grupos de tipos. Se definen una sola vez y los validadores los reutilizan.
    # ------------------------------------------------------------------
    OPERADORES_ARITMETICOS = frozenset({
        TokenType.SUMA,
        TokenType.RESTA,
        TokenType.MULTIPLICACION,
        TokenType.DIVISION,
        TokenType.MODULO,
    })

    OPERADORES_COMPARACION = frozenset({
        TokenType.IGUAL,
        TokenType.DIFERENTE,
        TokenType.MENOR,
        TokenType.MAYOR,
        TokenType.MENOR_IGUAL,
        TokenType.MAYOR_IGUAL,
    })

    OPERADORES_LOGICOS = frozenset({
        TokenType.AND,
        TokenType.OR,
        TokenType.NOT,
    })

    DELIMITADORES = frozenset({
        TokenType.DOS_PUNTOS,
        TokenType.COMA,
        TokenType.PUNTO,
        TokenType.PUNTO_COMA,
    })

    AGRUPACION = frozenset({
        TokenType.CORCHETE_IZQ,
        TokenType.CORCHETE_DER,
        TokenType.PAREN_IZQ,
        TokenType.PAREN_DER,
        TokenType.LLAVE_IZQ,
        TokenType.LLAVE_DER,
    })

    PALABRAS_CIERRE = frozenset({
        TokenType.FIN_SI,
        TokenType.FIN_MIENTRAS,
        TokenType.FIN_PARA,
        TokenType.FIN_REPETIR,
    })

    PALABRAS_CLAVE = frozenset({
        TokenType.SI,
        TokenType.SINO,
        TokenType.ENTONCES,
        TokenType.MIENTRAS,
        TokenType.PARA,
        TokenType.REPETIR,
        TokenType.FUNCION,
    }) | PALABRAS_CIERRE

    # ------------------------------------------------------------------
    # Constructor y representación
    # ------------------------------------------------------------------
    def __init__(self, type: TokenType, value: Any = None,
                 linea: int = 1, columna: int = 1, posicion: int = 0):
        self.type = type
        self.value = value
        self.linea = linea
        self.columna = columna
        self.posicion = posicion

    def __repr__(self) -> str:
        return (f"Token({self.type}, {self.value!r}, "
                f"linea={self.linea}, col={self.columna})")

    # ------------------------------------------------------------------
    # Métodos genéricos de comparación
    # ------------------------------------------------------------------
    def is_type(self, token_type: TokenType) -> bool:
        return self.type == token_type

    def matches(self, token_type: TokenType, value: Any = None) -> bool:
        """True si coincide el tipo y, cuando se indica, también el valor."""
        if self.type != token_type:
            return False
        return value is None or self.value == value

    # ------------------------------------------------------------------
    # Literales y palabras clave
    # ------------------------------------------------------------------
    def is_numeric(self) -> bool:
        return self.is_type(TokenType.NUMERO)

    def is_string(self) -> bool:
        return self.is_type(TokenType.CADENA)

    def is_boolean(self) -> bool:
        return self.is_type(TokenType.BOOLEANO)

    def is_keyword(self) -> bool:
        return self.type in self.PALABRAS_CLAVE

    # ------------------------------------------------------------------
    # OPERADORES (nuevos)
    # ------------------------------------------------------------------
    def is_arithmetic_operator(self) -> bool:
        """+  -  *  /  %"""
        return self.type in self.OPERADORES_ARITMETICOS

    def is_comparison_operator(self) -> bool:
        """==  !=  <  >  <=  >="""
        return self.type in self.OPERADORES_COMPARACION

    def is_logical_operator(self) -> bool:
        """y  o  !"""
        return self.type in self.OPERADORES_LOGICOS

    def is_operator(self) -> bool:
        """Cualquiera de los tres grupos anteriores."""
        return (self.is_arithmetic_operator()
                or self.is_comparison_operator()
                or self.is_logical_operator())

    def is_and(self) -> bool:
        return self.matches(TokenType.AND, "y")

    def is_or(self) -> bool:
        return self.matches(TokenType.OR, "o")

    def is_not(self) -> bool:
        return self.matches(TokenType.NOT, "!")

    # ------------------------------------------------------------------
    # DELIMITADORES Y AGRUPACIÓN
    # ------------------------------------------------------------------
    def is_delimiter(self) -> bool:
        """:  ,  .  ;"""
        return self.type in self.DELIMITADORES

    def is_grouping(self) -> bool:
        """(  )  {  }  [  ]"""
        return self.type in self.AGRUPACION

    # ------------------------------------------------------------------
    # Otros tipos
    # ------------------------------------------------------------------
    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    # ------------------------------------------------------------------
    # Estructuras de control (apertura)
    # ------------------------------------------------------------------
    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    # ------------------------------------------------------------------
    # PALABRAS CLAVE DE CIERRE (nuevas)
    # ------------------------------------------------------------------
    def is_end_if(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_end_while(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_end_for(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_end_repeat(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")

    def is_closing_keyword(self) -> bool:
        """fin_si, fin_mientras, fin_para o fin_repetir."""
        return self.type in self.PALABRAS_CIERRE
