# main.py
# Punto de entrada: pruebas de Token (flujo simulado + validadores) y del Scanner real.
# Autor: Manuel Valentín Canales García

from TokenTypes import TokenType
from Token import Token
from Scanner import Scanner, LexicalError

# Fragmento de código que fue "analizado"
CODIGO_FUENTE = 'avanzar 100\nsi verdadero entonces\n    rotulo "Hola Mundo"\nfin_si'


def firma(token):
    """Datos del token que se comparan entre la secuencia simulada y la real."""
    return (token.type, token.value, token.linea, token.columna, token.posicion)


def tipos(codigo):
    """Escanea 'codigo' y devuelve solo los tipos (sin el EOF final)."""
    return [t.type for t in Scanner(codigo).scan_tokens()][:-1]


def verificar(descripcion, condicion):
    print(f"  [{'OK' if condicion else 'FALLO'}] {descripcion}")
    if not condicion:
        raise AssertionError(descripcion)


def secuencia_simulada():
    # Declaración de tokens que emulan la lectura del compilador
    return [
        Token(TokenType.SENTENCIA, "avanzar", linea=1, columna=1, posicion=0),
        Token(TokenType.NUMERO, 100, linea=1, columna=9, posicion=8),
        Token(TokenType.NUEVA_LINEA, "\n", linea=1, columna=12, posicion=11),
        Token(TokenType.SI, "si", linea=2, columna=1, posicion=12),
        Token(TokenType.BOOLEANO, True, linea=2, columna=4, posicion=15),
        Token(TokenType.ENTONCES, "entonces", linea=2, columna=14, posicion=25),
        Token(TokenType.NUEVA_LINEA, "\n", linea=2, columna=22, posicion=33),
        Token(TokenType.SENTENCIA, "rotulo", linea=3, columna=5, posicion=38),
        Token(TokenType.CADENA, "Hola Mundo", linea=3, columna=12, posicion=45),
        Token(TokenType.NUEVA_LINEA, "\n", linea=3, columna=24, posicion=57),
        Token(TokenType.FIN_SI, "fin_si", linea=4, columna=1, posicion=58),
        Token(TokenType.EOF, "", linea=4, columna=7, posicion=64),
    ]


# ----------------------------------------------------------------------
# PARTE 1: flujo de tokens simulado
# ----------------------------------------------------------------------
def prueba_flujo_simulado():
    print("=== FLUJO DE TOKENS DEL SCANNER (SIMULADO) ===")
    for token in secuencia_simulada():
        print(token)
        print(token.is_numeric())
        print(token.is_keyword())

    print("\nHITO 1: Estructuras léxicas validadas con éxito.")


# ----------------------------------------------------------------------
# PARTE 2: validadores de Token (operadores, delimitadores, cierres)
# ----------------------------------------------------------------------
def prueba_validadores_token():
    print("\n=== VALIDADORES DE TOKEN ===")

    def tok(tipo, valor):
        return Token(tipo, valor, linea=1, columna=1, posicion=0)

    print("\n-- Operadores aritméticos --")
    for simbolo, tipo in [("+", TokenType.SUMA), ("-", TokenType.RESTA),
                          ("*", TokenType.MULTIPLICACION),
                          ("/", TokenType.DIVISION), ("%", TokenType.MODULO)]:
        t = tok(tipo, simbolo)
        verificar(f"'{simbolo}' -> is_arithmetic_operator, is_operator "
                  f"(y no comparación ni lógico)",
                  t.is_arithmetic_operator() and t.is_operator()
                  and not t.is_comparison_operator() and not t.is_logical_operator())

    print("\n-- Operadores de comparación --")
    for simbolo, tipo in [("==", TokenType.IGUAL), ("!=", TokenType.DIFERENTE),
                          ("<", TokenType.MENOR), (">", TokenType.MAYOR),
                          ("<=", TokenType.MENOR_IGUAL), (">=", TokenType.MAYOR_IGUAL)]:
        t = tok(tipo, simbolo)
        verificar(f"'{simbolo}' -> is_comparison_operator, is_operator "
                  f"(y no aritmético ni lógico)",
                  t.is_comparison_operator() and t.is_operator()
                  and not t.is_arithmetic_operator() and not t.is_logical_operator())

    print("\n-- Operadores lógicos --")
    for simbolo, tipo, extra in [("y", TokenType.AND, Token.is_and),
                                 ("o", TokenType.OR, Token.is_or),
                                 ("!", TokenType.NOT, Token.is_not)]:
        t = tok(tipo, simbolo)
        verificar(f"'{simbolo}' -> is_logical_operator, is_operator, validador propio",
                  t.is_logical_operator() and t.is_operator() and extra(t)
                  and not t.is_arithmetic_operator() and not t.is_comparison_operator())

    print("\n-- Delimitadores --")
    for simbolo, tipo in [(",", TokenType.COMA), (".", TokenType.PUNTO),
                          (";", TokenType.PUNTO_COMA), (":", TokenType.DOS_PUNTOS)]:
        t = tok(tipo, simbolo)
        verificar(f"'{simbolo}' -> is_delimiter (y no is_grouping)",
                  t.is_delimiter() and not t.is_grouping())

    print("\n-- Símbolos de agrupación --")
    for simbolo, tipo in [("(", TokenType.PAREN_IZQ), (")", TokenType.PAREN_DER),
                          ("{", TokenType.LLAVE_IZQ), ("}", TokenType.LLAVE_DER),
                          ("[", TokenType.CORCHETE_IZQ), ("]", TokenType.CORCHETE_DER)]:
        t = tok(tipo, simbolo)
        verificar(f"'{simbolo}' -> is_grouping (y no is_delimiter)",
                  t.is_grouping() and not t.is_delimiter())

    print("\n-- Palabras clave de cierre --")
    cierres = [
        ("fin_si", TokenType.FIN_SI, Token.is_end_if),
        ("fin_mientras", TokenType.FIN_MIENTRAS, Token.is_end_while),
        ("fin_para", TokenType.FIN_PARA, Token.is_end_for),
        ("fin_repetir", TokenType.FIN_REPETIR, Token.is_end_repeat),
    ]
    for palabra, tipo, validador in cierres:
        t = tok(tipo, palabra)
        solo_el_suyo = [v(t) for _, _, v in cierres].count(True) == 1
        verificar(f"'{palabra}' -> su validador, is_closing_keyword, is_keyword "
                  f"(y ningún otro cierre)",
                  validador(t) and t.is_closing_keyword() and t.is_keyword() and solo_el_suyo)

    print("\n-- Casos negativos --")
    verificar("'si' NO es palabra de cierre",
              not tok(TokenType.SI, "si").is_closing_keyword())
    verificar("un NUMERO no es operador, delimitador ni agrupación",
              not any([tok(TokenType.NUMERO, 5).is_operator(),
                       tok(TokenType.NUMERO, 5).is_delimiter(),
                       tok(TokenType.NUMERO, 5).is_grouping()]))

    print("\nHITO 2: Validadores de Token funcionando correctamente.")


# ----------------------------------------------------------------------
# PARTE 3: integración real Scanner + Token + TokenType
# ----------------------------------------------------------------------
def prueba_integracion_scanner():
    print("\n=== INTEGRACIÓN REAL: SCANNER + TOKEN ===")

    print("\n-- El Scanner reproduce exactamente la secuencia simulada --")
    reales = Scanner(CODIGO_FUENTE).scan_tokens()
    simulados = secuencia_simulada()
    verificar("misma cantidad de tokens", len(reales) == len(simulados))
    for real, esperado in zip(reales, simulados):
        print(f"  {real}")
        verificar(f"coincide con lo esperado: {esperado}", firma(real) == firma(esperado))

    print("\n-- Operadores --")
    verificar("aritméticos + - * / %",
              tipos("+ - * / %") == [TokenType.SUMA, TokenType.RESTA,
                                     TokenType.MULTIPLICACION, TokenType.DIVISION,
                                     TokenType.MODULO])
    verificar("comparación == != < > <= >=",
              tipos("== != < > <= >=") == [TokenType.IGUAL, TokenType.DIFERENTE,
                                           TokenType.MENOR, TokenType.MAYOR,
                                           TokenType.MENOR_IGUAL, TokenType.MAYOR_IGUAL])
    verificar("lógicos y o !",
              tipos("y o !") == [TokenType.AND, TokenType.OR, TokenType.NOT])
    verificar("'=' solo es asignación y '!x' separa NOT de ID",
              tipos("= !x") == [TokenType.ASIGNACION, TokenType.NOT, TokenType.ID])
    verificar("sin espacios: a<=b!=c",
              tipos("a<=b!=c") == [TokenType.ID, TokenType.MENOR_IGUAL, TokenType.ID,
                                   TokenType.DIFERENTE, TokenType.ID])

    print("\n-- Delimitadores y agrupación --")
    verificar(", . ; :",
              tipos(", . ; :") == [TokenType.COMA, TokenType.PUNTO,
                                   TokenType.PUNTO_COMA, TokenType.DOS_PUNTOS])
    verificar("( ) { } [ ]",
              tipos("( ) { } [ ]") == [TokenType.PAREN_IZQ, TokenType.PAREN_DER,
                                       TokenType.LLAVE_IZQ, TokenType.LLAVE_DER,
                                       TokenType.CORCHETE_IZQ, TokenType.CORCHETE_DER])

    print("\n-- Palabras clave de cierre registradas y vinculadas --")
    registro = Scanner("").keywords
    for palabra, tipo in [("fin_si", TokenType.FIN_SI),
                          ("fin_mientras", TokenType.FIN_MIENTRAS),
                          ("fin_para", TokenType.FIN_PARA),
                          ("fin_repetir", TokenType.FIN_REPETIR)]:
        verificar(f"'{palabra}' está en el diccionario del scanner como {tipo}",
                  registro.get(palabra) == tipo)

    print("\n-- Scanner + validadores de Token, programa completo --")
    programa = (
        "mientras x <= 10 y !terminado\n"
        "    para i : 1 , 5 ;\n"
        "        avanzar (x * 2 + 3.5) % 4\n"
        "    fin_para\n"
        "    repetir [ 3 ]\n"
        "        derecha 90 # giro\n"
        "    fin_repetir\n"
        "fin_mientras\n"
        "si a != b o c == d entonces\n"
        "    color rojo\n"
        "fin_si\n"
    )
    tokens = Scanner(programa).scan_tokens()
    cierres = [t.value for t in tokens if t.is_closing_keyword()]
    verificar("cierres detectados en orden con is_closing_keyword",
              cierres == ["fin_para", "fin_repetir", "fin_mientras", "fin_si"])
    verificar("is_end_while / is_end_for / is_end_repeat / is_end_if sobre el flujo real",
              [sum(1 for t in tokens if f(t)) for f in
               (Token.is_end_while, Token.is_end_for, Token.is_end_repeat, Token.is_end_if)]
              == [1, 1, 1, 1])
    verificar("9 operadores en total: <= y ! * + % != o == (cuenta con is_operator)",
              sum(1 for t in tokens if t.is_operator()) == 9)
    verificar("delimitadores: ':' ',' ';' (3)",
              sum(1 for t in tokens if t.is_delimiter()) == 3)
    verificar("agrupación: ( ) [ ] (4)",
              sum(1 for t in tokens if t.is_grouping()) == 4)
    verificar("el último token es EOF", tokens[-1].is_eof())
    verificar("el comentario '# giro' se reconoce",
              any(t.is_comment() and t.value == "giro" for t in tokens))

    print("\n-- Errores léxicos --")
    for descripcion, codigo in [("carácter desconocido", "avanzar @"),
                                ("cadena sin cerrar", 'rotulo "hola')]:
        try:
            Scanner(codigo).scan_tokens()
            verificar(f"{descripcion} debe lanzar LexicalError", False)
        except LexicalError as error:
            verificar(f"{descripcion}: {error}", True)

    print("\nHITO 3: Scanner integrado con Token y TokenType sin romper el flujo base.")


def main():
    prueba_flujo_simulado()
    prueba_validadores_token()
    prueba_integracion_scanner()
    print("\n=== TODAS LAS PRUEBAS PASARON ===")


if __name__ == "__main__":
    main()
