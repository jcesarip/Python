###Paso 1
### En este taller, crearás un extractor de PIN. Los dígitos del PIN están ocultos en cada línea de un poema.

def pin_extractor(pome):
    pass

### Paso 2
### Necesitarás una variable para almacenar el código secreto mientras lo descifras

def pin_extractor(pome):
    secret_code = ''

### Paso 3
## Mientras trabajas en la función, sería útil tener una llamada a la función para depurar. 

def pin_extractor(pome):
    secret_code = ''

poem = '\nStars and the moon \nshine in the sky \nwhite and bright \nuntil the end of the night'
pin_extractor(poem)

### Paso 4
###  Ahora que has agregado una llamada a función, puedes ver cualquier error creado dentro de la función en la terminal, y siempre puedes usar print para ver el valor de las cosas. Usa el método split dentro de la función para dividir la cadena en una lista de líneas. 

def pin_extractor(poem):
    secret_code = ''
    lines = poem.split('\n')

poem = """Stars and the moon
shine in the sky
white and bright
until the end of the night"""

### Paso 5
### Necesitas trabajar en cada línea de forma independiente: crea un ciclo sobre lines que use line como variable del ciclo. Dentro del ciclo, imprime line.

