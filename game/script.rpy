# Coloca el código de tu juego en este archivo.
#declaracion para los puntos de las rutas
default puntos_A =0
default puntos_B =0
default puntos_C =0
# Declara los personajes usados en el juego como en el ejemplo:
#intereses amorosos
define A = Character("Mysty")
define B = Character("Ginevra")
define C = Character("Henrietta")
#protagonista
define P = Character("Aiden")
#secundarios
define B1 = Character("Abuela")
define B2 = Character("Abuelo")
# El juego comienza aquí.

label start:

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" or "bg room.jpg" para que se muestre aquí.

   # scene bg room

    # Muestra un personaje: Se usa un marcador de posición. Es posible
    # reemplazarlo añadiendo un archivo llamado "eileen happy.png" al directorio
    # 'images'.

    #  show eileen happy

    # Presenta las líneas del diálogo.
    
    " En el comienzo cuando la evolucion estaba en su punto algido,tomo varias ramas dificiles de imaginar. paralelas entre si, pero con un mismo objetivo"
    " Ehhh"
    "Esperen "
    " ¿por que  estoy narrando esto como si fuera una pelicula del 77 que inicia por su IV parte? ¿Aquien le importa esto?"
    " ..... "
    " ....."
    " ....."
    " ....."
    " ....."
    " Wow Espera Sigues Aqui"
    " Bueno vamos al grano "
    " Despues de mucho timepo pero MUUUUUCHO tiempo tenemos espescies de diferentes ambitos."
    "Bipedas"
    " sehh no suena tan interesante verdad"
    " bueno pero prosigamos"
    "si en su mayoria son bipedas aun que no lo creas tienen diferentes cualidades pero la mas numerosa somos nosotros los humanos"
    #muestra la escena del aeropuerto
    "Siglo 21 mexico"
    show Aiden at left 
    "estoy apunto de abordar  un avion"
    " Mis abuelos me acompañaron hasta la sala de espera , que es lo maximo que te dejan hacer de que pusieran esas malditas flias de seguridad.Los dos con la cara de que van al funeral de alguien, que si lo pienso bien mi funeral sera quedarme aqui"
    "Al fin me aceptaron la ciudadania 18 años esperando ese papel y llego justoa tiempo para que me mandaran a otro lado tipico"
    " Me voy ala isla Nueva Constantinopla ,yep nombre raro para un lugar que basicamente es el punto de reunion de todas las especies que existen algunas en peligro de extincion incluidas.Suena Dramatico,pero es lo que hay."
    P "Hasta pronto, abuelitos.Prometo venir  visitarlos lo mas seguido posible"
    show Abuela at right 
    B1"Cuidate mucho, hijo mio. Ya sabes que aqui estaremos siempre para ti"
    P"Si, Abuela.Lose"
    "Y lo se de verdad Ese es el problema"
    #escena llegada ala isla
    "Al bajar del avión, mis padres estaban ahí esperándome. Los dos con cara de misión cumplida, como si acabaran de terminar un videojuego difícil en el que yo era el jefe final."
    "¿Quién en su sano juicio pare a un hijo en otro país? Los mexicanos, aparentemente. Aunque lo mío fue al revés: ellos son de la isla, yo nací en México por una serie de eventos que algún día alguien me explicará de manera satisfactoria."
    "El plan de mis padres era simple: cumples dieciocho, entras a la universidad, y la universidad resulta que está aquí. Lógica impecable si la tuya no es la vida que ya tenías hecha en otro lugar. Pero bueno."
    "El que más resaltaba era mi hermano mayor, Michael. Un tipo alto, con la misma cara que yo pero como si alguien hubiera abierto las opciones del personaje y hubiera subido todos los atributos físicos al máximo. Claramente a mí me tocó la versión base del modelo."



    # Finaliza el juego:

    return
