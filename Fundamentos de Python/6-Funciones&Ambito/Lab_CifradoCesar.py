### En este taller, crearás un programa que implemente un cifrado César, un método de encriptación que desplaza las letras del alfabeto para codificar mensajes. 

##Paso1 - variable llamada shift y asigna el valor 5 a tu nueva variable.
shift = 5

##Paso2 - Declara otra variable llamada alphabet
alphabet = 'abcdefghijklmnopqrstuvwxyz'

##Paso3 - crear una nueva versión de tu alfabeto que comience en la posición indicada por el desplazamiento. 

shifted_alphabet = alphabet[shift:]
print(shifted_alphabet)

##Paso4 - Modifica la asignación existente de la variable shifted_alphabet: usa la sintaxis de slicing para extraer la primera porción faltante de alphabet y concatenarla a alphabet[shift:].

shifted_alphabet = alphabet[shift:] + alphabet[0:shift] 
print(shifted_alphabet)

###Paso5 y 6  -  El método str.maketrans() toma dos cadenas de igual longitud y devuelve una tabla de traducción que asigna cada carácter de la primera cadena al carácter correspondiente de la segunda cadena. Cada carácter en la tabla de traducción se almacena como un ordinal Unicode, un número que identifica de forma única al carácter.

translation_table = str.maketrans(alphabet, shifted_alphabet) #{97: 65, 98: 66, 99: 67....}

###Paso7 -  Declare una nueva variable llamada text y asígnale la cadena hello world. Este será el mensaje para encriptar.
text = 'hello world'

###Paso8 - El método translate() toma como argumento la tabla de traducción generada por str.maketrans(). Se llama en una cadena y devuelve una copia de la cadena original donde los caracteres han sido reemplazados según la tabla de traducción

encrypted_text = text.translate(translation_table) #mjqqt btwqi


###Paso9 - Ahora imprime encrypted_text
print(encrypted_text) #mjqqt btwqi

###Paso10 - A continuación, harás que tu código sea reutilizable para que pueda encriptar diferentes mensajes.

def caesar():
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shift = 5
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table =  str.maketrans(alphabet, shifted_alphabet)
    text= 'hello world'
    encrypted_text =  text.translate(translation_table)
    print(encrypted_text)

##Paso11 - Dale a tu función dos parámetros llamados text y shift, y elimina las declaraciones de ambas variables, text y shift, del cuerpo de la función caesar
def caesar(text,shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table =  str.maketrans(alphabet, shifted_alphabet)
    encrypted_text =  text.translate(translation_table)
    print(encrypted_text)

##Paso12  - prueba la función caesar llamándola con la cadena freeCodeCamp y el número 3 como argumentos. Asignar la llamada de función a una variable llamada encrypted_text.

encrypted_text = caesar('freeCodeCamp',3) #iuhhCrghCdps

##Paso13 / 14 - sentencia return se usa para devolver un valor desde una función
def caesar(text, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text) ##iuhhCrghCdps

##Paso15 - los caracteres en mayúscula no se han modificado. Esto ocurre porque la tabla de traducción no incluye letras mayúsculas.

def caesar(text, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(),shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)


##Paso16 -  Al comienzo del cuerpo de tu función, crea una estructura if. Por ahora, usa True como condición, y dentro del cuerpo de la estructura if devuelve la cadena Shift must be an integer value.

def caesar(text, shift):
    if True:
        return 'Shift must be an integer value.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)


##Paso17 - Reemplace la condición actual de su declaración if con una llamada a isinstance(). Pase shift como el primer argumento, y int como el segundo argumento.

def caesar(text, shift):

    if isinstance(shift,int):
        return 'Shift must be an integer value.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

##Paso18 - Utiliza el operador not para corregir la condición de la instrucción if para que la función devuelva Shift must be an integer value. cuando shift no es un entero.
def caesar(text, shift):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

###Paso19 - Usa el operador or para agregar una segunda condición a tu sentencia if que verifique si shift es un booleano con isinstance(shift, bool). 

def caesar(text, shift):

    if not isinstance (shift, int) or isinstance(shift,bool):
        return 'Shift must be an integer value.'
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

###Paso20  - Tu función no debe aceptar un desplazamiento negativo o cero. Por lo tanto, después de tu primera sentencia if, crea otra sentencia if que verifique si shift es menor que 1 y devuelva la cadena Shift must be a positive integer.

def caesar(text, shift):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'
    if shift < 1:
        return 'Shift must be a positive integer.'
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

###Paso 21 -  el desplazamiento para cifrar el texto debe ser un entero positivo. Sin embargo, no puede exceder 25 (el último índice de alphabet). Agrega una segunda condición a la declaración if que verifique si shift es mayor que 25.

def caesar(text, shift):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'
    
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

###Paso22 - especificar un valor por defecto para los parámetros en una función. Agrega un tercer parámetro llamado encrypt a la función y asígnale un valor por defecto de True.
def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

##Paso23 - determinar si la función debe cifrar el texto que se le pasa (comportamiento predeterminado, encrypt=True), o si debe descifrar un mensaje cifrado.

def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    
    if not encrypt:
        shift = -shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)


###Paso 24  -  Declara dos funciones llamadas encrypt y decrypt, ambas con parámetros text y shift.

def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)
def decrypt(text, shift):
    return caesar(text, shift, False)

encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

##Paso25 - Es hora de probar la función encrypt. Usando los mismos argumentos, reemplaza tu llamada a caesar con una llamada a encrypt.

def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

encrypted_text = encrypt('freeCodeCamp', 3)
print(encrypted_text)

###Paso 26 - Ahora vas a probar la función decrypt. Reemplaza el valor asignado a encrypted_text con la siguiente cadena, que representa un mensaje para descifrar: Pbhentr vf sbhaq va hayvxryl cynprf.

def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

encrypted_text = ('Pbhentr vf sbhaq va hayvxryl cynprf.')
print(encrypted_text)
decrypted_text = decrypt(encrypted_text,13)
print(decrypted_text)  #Courage is found in unlikely places.
