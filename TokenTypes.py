from enum import Enum, auto


class TokenType(Enum):

    NUMERO = auto()
    CADENA = auto()
    BOOLEANO = auto()
    ID = auto()
    COLOR = auto()
    DIRECCION = auto()
    SENTENCIA = auto()


    SI = auto()
    SINO = auto()
    ENTONCES = auto()
    MIENTRAS = auto()
    PARA = auto()
    REPETIR = auto()
    FUNCION = auto()


    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()


    SUMA = auto()               
    RESTA = auto()              
    MULTIPLICACION = auto()     
    DIVISION = auto()           
    MODULO = auto()             


    IGUAL = auto()              
    DIFERENTE = auto()          
    MENOR = auto()              
    MAYOR = auto()              
    MENOR_IGUAL = auto()        
    MAYOR_IGUAL = auto()        


    AND = auto()                
    OR = auto()                 
    NOT = auto()                


    ASIGNACION = auto()         


    PAREN_IZQ = auto()          
    PAREN_DER = auto()          
    LLAVE_IZQ = auto()          
    LLAVE_DER = auto()          
    CORCHETE_IZQ = auto()       
    CORCHETE_DER = auto()       


    COMA = auto()               
    PUNTO = auto()              
    PUNTO_COMA = auto()         
    DOS_PUNTOS = auto()         


    PREGUNTA = auto()           
    AMPERSAND = auto()          
    NUEVA_LINEA = auto()
    COMENTARIO = auto()
    EOF = auto()
