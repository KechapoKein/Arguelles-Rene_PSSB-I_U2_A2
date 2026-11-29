# Scanner.py
# Motor de escaneo: recorre el código fuente y produce la lista de tokens.
# Autor: Manuel Valentín Canales García

from typing import Any, Dict, List

from TokenTypes import TokenType
from Token import Token


class LexicalError(Exception):
    """Error léxico (carácter desconocido, cadena sin cerrar, etc.)."""


class Scanner:
    def __init__(self, fuente: str):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0

        # Palabras clave y sus correspondientes tipos de token
        self.keywords: Dict[str, TokenType] = {
            'si': TokenType.SI,
            'sino': TokenType.SINO,
            'entonces': TokenType.ENTONCES,
            'fin_si': TokenType.FIN_SI,
            'mientras': TokenType.MIENTRAS,
            'fin_mientras': TokenType.FIN_MIENTRAS,
            'para': TokenType.PARA,
            'fin_para': TokenType.FIN_PARA,
            'repetir': TokenType.REPETIR,
            'fin_repetir': TokenType.FIN_REPETIR,
            'funcion': TokenType.FUNCION,
            'verdadero': TokenType.BOOLEANO,
            'falso': TokenType.BOOLEANO,
            'y': TokenType.AND,
            'o': TokenType.OR,
        }

        # Instrucciones específicas de turtle
        self.turtle_instructions = {
            'avanzar', 'retroceder', 'derecha', 'izquierda', 'posicionar',
            'poner_x', 'poner_y', 'circulo', 'velocidad', 'bajar_lapiz',
            'levantar_lapiz', 'grosor_lapiz', 'color_lapiz', 'rellenar_color',
            'comenzar_relleno', 'terminar_relleno', 'reiniciar', 'limpiar',
            'escribir', 'mostrar_tortuga', 'ocultar_tortuga', 'forma',
            'posicion', 'coord_x', 'coord_y', 'direccion', 'distancia',
            'grados', 'radianes', 'esta_bajado', 'color', 'es_visible',
            'girar', 'grosor', 'rotulo',
        }

        # Colores predefinidos
        self.colors = {
            'rojo', 'azul', 'verde', 'amarillo', 'negro', 'blanco',
            'naranja', 'morado', 'rosa', 'gris', 'marron', 'cyan',
        }

        # Direcciones predefinidas
        self.directions = {'norte', 'sur', 'este', 'oeste'}

    # ------------------------------------------------------------------
    # Bucle principal
    # ------------------------------------------------------------------
    def scan_tokens(self) -> List[Token]:
        """Escanea todo el código fuente y devuelve una lista de tokens"""
        while not self.is_at_end():
            self.inicio = self.actual
            self.scan_token()

        # Token de fin de archivo (el lexema vacío empieza donde terminó todo)
        self.inicio = self.actual
        self.add_token(TokenType.EOF, "")
        return self.tokens

    def scan_token(self):
        """Procesa el siguiente símbolo"""
        c = self.advance()

        # Tokens de un solo carácter
        if c == '(':
            self.add_token(TokenType.PAREN_IZQ)
        elif c == ')':
            self.add_token(TokenType.PAREN_DER)
        elif c == '{':
            self.add_token(TokenType.LLAVE_IZQ)
        elif c == '}':
            self.add_token(TokenType.LLAVE_DER)
        elif c == '[':
            self.add_token(TokenType.CORCHETE_IZQ)
        elif c == ']':
            self.add_token(TokenType.CORCHETE_DER)
        elif c == ',':
            self.add_token(TokenType.COMA)
        elif c == '.':
            self.add_token(TokenType.PUNTO)
        elif c == ';':
            self.add_token(TokenType.PUNTO_COMA)
        elif c == ':':
            self.add_token(TokenType.DOS_PUNTOS)
        elif c == '?':
            self.add_token(TokenType.PREGUNTA)
        elif c == '&':
            self.add_token(TokenType.AMPERSAND)

        # Operadores de uno o dos caracteres
        elif c == '=':
            self.add_token(TokenType.IGUAL if self.match('=') else TokenType.ASIGNACION)
        elif c == '!':
            self.add_token(TokenType.DIFERENTE if self.match('=') else TokenType.NOT)
        elif c == '<':
            self.add_token(TokenType.MENOR_IGUAL if self.match('=') else TokenType.MENOR)
        elif c == '>':
            self.add_token(TokenType.MAYOR_IGUAL if self.match('=') else TokenType.MAYOR)

        # Operadores aritméticos
        elif c == '+':
            self.add_token(TokenType.SUMA)
        elif c == '-':
            self.add_token(TokenType.RESTA)
        elif c == '*':
            self.add_token(TokenType.MULTIPLICACION)
        elif c == '/':
            self.add_token(TokenType.DIVISION)
        elif c == '%':
            self.add_token(TokenType.MODULO)

        # Espacios en blanco
        elif c in ' \t\r':
            pass  # Ignorar espacios en blanco

        # Nueva línea
        elif c == '\n':
            self.add_token(TokenType.NUEVA_LINEA)
            self.linea += 1
            self.columna = 1  # la siguiente línea empieza en la columna 1

        # Comentarios de una línea
        elif c == '#':
            self.comment()

        # Cadenas de texto
        elif c == '"':
            self.string()

        # Números
        elif self.is_digit(c):
            self.number()

        # Identificadores y palabras clave
        elif c.isalpha() or c == '_':
            self.identifier()

        else:
            # Carácter no reconocido
            raise LexicalError(
                f"Carácter no reconocido '{c}' en línea {self.linea}, "
                f"columna {self.columna_inicio()}"
            )

    # ------------------------------------------------------------------
    # Reglas para lexemas de longitud variable
    # ------------------------------------------------------------------
    def comment(self):
        """# ... hasta el final de la línea (no consume el salto de línea)"""
        while self.peek() != '\n' and not self.is_at_end():
            self.advance()
        self.add_token(TokenType.COMENTARIO, self.fuente[self.inicio + 1:self.actual].strip())

    def string(self):
        """Cadena entre comillas dobles (en una sola línea)"""
        while self.peek() != '"' and self.peek() != '\n' and not self.is_at_end():
            self.advance()

        if self.is_at_end() or self.peek() == '\n':
            raise LexicalError(
                f"Cadena sin cerrar en línea {self.linea}, columna {self.columna_inicio()}"
            )

        self.advance()  # comilla de cierre
        valor = self.fuente[self.inicio + 1:self.actual - 1]
        self.add_token(TokenType.CADENA, valor)

    def number(self):
        """Entero o decimal (3, 3.14)"""
        while self.is_digit(self.peek()):
            self.advance()

        es_decimal = False
        if self.peek() == '.' and self.is_digit(self.peek_next()):
            es_decimal = True
            self.advance()  # el punto
            while self.is_digit(self.peek()):
                self.advance()

        texto = self.fuente[self.inicio:self.actual]
        self.add_token(TokenType.NUMERO, float(texto) if es_decimal else int(texto))

    def identifier(self):
        """Identificador, palabra clave, instrucción, color o dirección"""
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()

        texto = self.fuente[self.inicio:self.actual]

        if texto == 'verdadero':
            self.add_token(TokenType.BOOLEANO, True)
        elif texto == 'falso':
            self.add_token(TokenType.BOOLEANO, False)
        elif texto in self.keywords:
            self.add_token(self.keywords[texto])
        elif texto in self.turtle_instructions:
            self.add_token(TokenType.SENTENCIA)
        elif texto in self.colors:
            self.add_token(TokenType.COLOR)
        elif texto in self.directions:
            self.add_token(TokenType.DIRECCION)
        else:
            self.add_token(TokenType.ID)

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------
    def add_token(self, token_type: TokenType, value: Any = None):
        """Añade un nuevo token a la lista"""
        if value is None:
            value = self.fuente[self.inicio:self.actual]

        self.tokens.append(Token(
            type=token_type,
            value=value,
            linea=self.linea,
            columna=self.columna_inicio(),
            posicion=self.inicio
        ))

    def columna_inicio(self) -> int:
        """Columna exacta donde empieza el lexema actual"""
        return self.columna - (self.actual - self.inicio)

    def advance(self) -> str:
        """Devuelve el siguiente carácter a analizar y avanza la posición"""
        if self.is_at_end():
            return '\0'

        c = self.fuente[self.actual]
        self.actual += 1
        self.columna += 1
        self.posicion += 1
        return c

    def match(self, esperado: str) -> bool:
        """Consume el siguiente carácter solo si es el esperado"""
        if self.is_at_end() or self.fuente[self.actual] != esperado:
            return False
        self.advance()
        return True

    def peek(self) -> str:
        """Mira el carácter actual sin consumirlo"""
        if self.is_at_end():
            return '\0'
        return self.fuente[self.actual]

    def peek_next(self) -> str:
        """Mira el carácter que sigue al actual sin consumirlo"""
        if self.actual + 1 >= len(self.fuente):
            return '\0'
        return self.fuente[self.actual + 1]

    @staticmethod
    def is_digit(c: str) -> bool:
        return '0' <= c <= '9'

    def is_at_end(self) -> bool:
        """Verifica si se ha llegado al final del código fuente"""
        return self.actual >= len(self.fuente)
