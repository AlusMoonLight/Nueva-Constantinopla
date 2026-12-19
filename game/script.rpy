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
define E = Character("Estudiante Desconocido")
define R = Character("Rodrigo")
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
    #muestra la  escena del aeropuerto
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
    hide Abuela 
    # escena llegada ala isla
    "Al bajar del avión, mis padres estaban ahí esperándome. Los dos con cara de misión cumplida, como si acabaran de terminar un videojuego difícil en el que yo era el jefe final."
    "¿Quién en su sano juicio pare a un hijo en otro país? Los mexicanos, aparentemente. Aunque lo mío fue al revés: ellos son de la isla, yo nací en México por una serie de eventos que algún día alguien me explicará de manera satisfactoria."
    "El plan de mis padres era simple: cumples dieciocho, entras a la universidad, y la universidad resulta que está aquí. Lógica impecable si la tuya no es la vida que ya tenías hecha en otro lugar. Pero bueno."
    "El que más resaltaba era mi hermano mayor, Michael. Un tipo alto, con la misma cara que yo pero como si alguien hubiera abierto las opciones del personaje y hubiera subido todos los atributos físicos al máximo. Claramente a mí me tocó la versión base del modelo."
    
    
    "Me miró con la misma expresión que tiene la gente cuando llega alguien a una reunión sin ser invitado."
    "Tranquilo, viejo. Voy a vivir en el dormitorio de la universidad, no en tu cuarto."
    "Saludé a todos, me llevaron a la universidad... y me dejaron ahí."
    "Malditos."
    "Bueno. Es hora de empezar."

     #  escena 4: Lunes — Pasillo del campus / Primer encontronazo
     #pasillo_campus 

    "Algo que no mencioné todavía: mido 1.67 m."
    "En México eso no era un problema. En México era una estadística. Aquí, rodeado de dinosaurios, mapaches, buitres y lo que sea que haya decidido matricularse este semestre, eso se convierte en que literalmente no puedo ver la cara del tipo que me tiene acorralado contra la pared porque su torso me bloquea el horizonte visual completo."

    E "Oye. Tú. ¿Quién eres? ¿Qué haces aquí? Y más importante... ¿por qué no tienes personalidad? Eso es demasiado cliché."

    menu:
        "Hacer un chiste y retirarse.":
            $ aiden_tono_broma = True
            P "Mira, lo del cliché lo entiendo, pero aquí entre nos... tú tampoco eres muy original intimidando gente en el pasillo."
            "Me alejé antes de que tuviera que tomarme eso en serio. Hay batallas que no valen la pena."

        "Ignorarlo y seguir caminando.":
            "..."
            "Bien. Esto es exactamente lo que esperaba de una novela visual."
            "Me alejé de ahí. Hay batallas que claramente no valen la pena, y esta era una de ellas."

     #  escena 5: Lunes — Exploración del campus
   

    "El campus es objetivamente demasiado grande para alguien que llegó ayer. No es que esté perdido. Es que cada vez que le pregunto a alguien dónde queda algo, me señalan en una dirección diferente. Llevaba tres indicaciones contradictorias y decidí que explorar a ciegas era estadísticamente igual de eficiente."
    "Lo bueno de ser nuevo es que nadie espera nada de ti todavía. Lo malo es lo mismo."
    "Caminando por los pasillos noto que todo el mundo aquí se mueve con una seriedad que me parece exagerada para un lunes de primera semana. Como si ya tuvieran algo que perder. Demonios, chicos, no son japoneses. Ellos al menos le meten otras personalidades aunque sean así en la realidad."
    "Me regresé al cuarto. Lo bueno es que no hay dormitorios compartidos."

     #  escena 6: Martes — Primer avistamiento de Misty (pasillo)
    

    "Clases de lenguas y matemáticas generales, en lo que decido en qué especializarme. Dos horas después tenía hambre, así que me dirigí a la cafetería."
    "Un grupo de chicas caminaba en dirección contraria. Alguien dentro del grupo intentó un chiste, pero nadie respondió. El silencio era incómodo."

    menu:
        "Hacer un comentario de pasada.":
            $ puntos_A += 1
            P "Al menos pongan una pista de risa de fondo para orientar al público."
            "Nadie reacciona. Casi nadie. Desde el fondo del grupo se escucha algo que podría ser una risa, cortada antes de terminar."
            "Ya había doblado la esquina."

        "Pasar de largo sin decir nada.":
            "Pasé de largo. No era mi momento ni mi grupo."

     #  escena 7: Martes — Incidente en la cafetería / Primera aparición de Henrietta
    
    "Estaba terminando algo que en la carta llamaban bistec pero que en la práctica era una conversación filosófica entre la carne y la incertidumbre, cuando alguien pasó corriendo por el pasillo central y un tipo alto le puso el pie."
    "Una bandeja metálica chocó contra el suelo. Silencio inmediato. Todos voltearon."

    menu:
        "Levantarse e intervenir con un chiste.":
            $ puntos_C += 1
            P "Oigan, tranquilos. Eso fue un ensayo. La presentación oficial es el jueves."
            "Silencio. Grillos metafóricos."
            P "Oigan, están muy cerca de los grillos. Les van a robar el momento."
            "Tampoco funcionó."
            "Tomé mi charola y seguí con mi día."

        "Quedarse sentado y seguir comiendo.":
            "Seguí comiendo. No era mi drama."
            "Bueno, técnicamente era el drama de todos porque éramos como cincuenta personas ahí paradas en silencio. Pero no era mi drama."

     #  escena 8: Miércoles — Encuentro con Misty en el pasillo
    
    "Los precios en el campus son lo que son. Con el apoyo de mis padres alcanza, pero 'alcanza' y 'alcanza para vivir bien' son dos países distintos. Todavía tenía ahorros, pero los ahorros tienen fecha de vencimiento."

    show misty at right 
    A "El viernes hay una fiesta. Algo casual, sin compromisos."
    "Me pasó una dirección sin dar más explicaciones y se marchó."
    hide misty

    "¿Raro? Bueno. A la pizzería."

     #  escena 9: Miércoles — Primera visita a la pizzería / Primera aparición de Ginevra
     
    show ginevra at right 

    P "Buenas. Vi en un folleto que buscaban empleados."
    "Silencio. Me miraba como si yo fuera un horror cósmico materializado sin previo aviso."
    P "¿Están contratando?"
    "Silencio."
    "Tres segundos más, que es el límite razonable antes de que la situación empiece a afectar tu dignidad."

    menu:
        "Esperar un poco más antes de irse.":
            P "Oye, no muerdo. Creo."
            "Ella parpadeó y tuvo un pequeño movimiento, pero nada más."
            "Nada. Me fui. Concluí que era una mamona, aunque algo en esa reacción no cuadraba del todo."

        "Agradecer e irse.":
            P "Bueno. Gracias de todas formas."
            "Me fui. Concluí que era una mamona, que es la conclusión lógica con la información disponible."

    hide ginevra 

     #  escena 10: Miércoles — ¿Volver a intentarlo? (CANDADO DE RUTA B)


    "Bueno. Eso fue raro."
    "El caso es que siguen contratando. Y yo sigo necesitando trabajo."

    menu:
        "Volver a entrar e insistir.":
            $ ruta_B_abierta = True
            $ puntos_B += 1
            show ginevra at right 
            P "Perdona. Segunda oportunidad para los dos."
            "Ella me miró. Esta vez no se congeló del todo, solo casi."
            B "¿Cuándo puedes empezar?"
            P "El lunes."
            hide ginevra 

        "Dejarlo para otro día.":
            $ ruta_B_abierta = False
            "Lo dejé para otro día. O para nunca. Ya veré."

     #  escena 11: Jueves — Mensaje de Rodrigo
    
    "Bueno, llegó el jueves. Otro día más que se va."
    "Me dispuse a salir y vi en el celular un mensaje nuevo."

    R "oye wey, llegaste bien? qué has estado haciendo? cuéntamelo todo."

    "Me quedé un momento pensando con el celular en la mano. México seguía ahí. Aunque ya no los viera, seguían existiendo."

    menu:
        "Contestar con un gif y seguir el día.":
            "Le contesté con un gif. Él me lo devolvió. Me preguntó si quería jugar un videojuego, así que pospuse el plan de explorar y acepté. Solo lo corté porque tenía que ir a clase."

        "Contarle cómo te sientes de verdad.":
            $ rodrigo_sincero = True
            P "Honestamente... raro. No sé. Como que todo está bien pero se siente prestado. Como si en cualquier momento alguien viniera a reclamar la escenografía."
            R "wey eso suena a que necesitas comer algo rico"
            "Típico Rodrigo. Tenía razón, igual."

    jump viernes_bifurcacion

# 4.  escena 12: VIERNES — BIFURCACIÓN PRINCIPAL
label viernes_bifurcacion:
    

    "Pasó otro día genérico. Llegó la tarde y sin nada que hacer pensé en mis opciones."
    "Esto era nuevo. En México siempre había algo — alguien aparecería en el momento oportuno, o había algún lugar a dónde ir, el ruido constante de fondo, ya sabías qué hacer a cada paso. Aquí todavía no tenía rutina que seguir."
    "Había tres cosas que podía hacer."
    "La primera era la chica del pasillo, la que me invitó a una fiesta. Había dicho que sería algo casual y sin compromiso."
    "En segundo lugar estaba la pizzería. Todavía estaban contratando y yo todavía necesitaba trabajo."
    "Y por último, llegó un mensaje de un número desconocido. El mensaje decía:"

    C "Soy del periódico universitario. Eres nuevo e interesante. Cinco minutos, cuando quieras."

    "Sopesé las opciones. Ninguna parecía especialmente interesante."
    "Elegí una."

    menu:
        "Ir a la fiesta.":
            jump ruta_a_misty

        "Volver a la pizzería." if ruta_B_abierta:
            jump ruta_b_ginevra

        "Contestar el mensaje.":
            jump ruta_c_henrietta


# 5.   escenas 12A, 12B Y 12C

label ruta_a_misty:
    
    show aiden at left

    "La fiesta no era lo que esperaba, contraria a lo que la chica había dicho."
    "Demasiada gente, demasiado ruido, demasiados grupos ya formados que no necesitan a nadie más. Me serví algo, encontré una pared cómoda y decidí que eso contaba como socializar."
    "Entonces apareció ella."
    "No fue una entrada dramática. Solo era la persona que todos estaban mirando sin que ella pareciera notarlo, o sin que le importara, que es peor."

    show misty at right 
    A "Tú eres el del pasillo."
    P "El mismo."

    if puntos_A > 0:
        A "Esa broma del martes era graciosa."
        P "Lo sé."

    menu:
        "Seguir en silencio y darle un sorbo a lo que tienes.":
            "Le di un sorbo a lo que tenía en la mano. Silencio."
            P "¿Y tú cómo te llamas?"
            A "Misty."
            P "Aiden."
            A "Ya sé."
            P "Claro que sí."
            "Silencio. No incómodo. Raro."

        "Preguntarle cómo sabe quién eres.":
            P "¿Cómo sabes quién soy?"
            A "La isla es pequeña. Los nuevos se notan."
            P "Ajá. ¿Y cómo te llamas tú?"
            A "Misty."
            "Silencio. No incómodo. Raro."

    "Fin del Acto 1 — Ruta A (Misty)."
    return

label ruta_b_ginevra:
    
    show aiden at left

    "Volver era, objetivamente, una decisión cuestionable."
    "La última vez nadie me habló. Pero el dinero seguía siendo el dinero, y la pizzería seguía siendo el lugar más cercano que contrataba, así que empujé la puerta y entré por segunda vez en la semana."

    show ginevra at right 
    "Ginevra me miró. Me paré frente a la caja y esperé."
    P "La semana pasada vine a preguntar por el trabajo. No sé si te acuerdas."
    "Algo en la cara de Ginevra cambió. Muy poco, pero cambió."
    B "Me acuerdo."

    menu:
        "Ir directo al grano — preguntar por el trabajo.":
            P "¿Sigue disponible?"
            "Una pausa."
            B "Sí."
            P "Bien."
            "Saqué el celular para apuntar el horario. Ginevra me lo dio mirando la pantalla, no a mí."
            P "Hasta el lunes entonces."
            "Al cerrarse la puerta, ella soltó el aire."

        "Preguntarle si está bien primero.":
            P "Oye, ¿estás bien? La otra vez parecía que te había asustado o algo."
            "Ginevra me miró un segundo demasiado largo."
            B "Estoy bien."
            P "Ah. Bien. ¿Sigue disponible el trabajo?"
            B "Sí."

    "Fin del Acto 1 — Ruta B (Ginevra)."
    return

label ruta_c_henrietta:
    
    show aiden at left

    "'Cinco minutos' era obviamente mentira. Nadie pide cinco minutos y son cinco minutos. Pero contesté de todas formas porque no tenía nada mejor que hacer y la curiosidad ganó."

    show henrietta at right 
    C "Gracias por venir."
    P "Cinco minutos."
    C "Claro."
    C "¿Por qué viniste a la isla?"
    P "Mi familia vive aquí."
    C "¿Y eso es todo?"

    menu:
        "¿Debería haber más?":
            P "¿Debería haber más?"
            "Henrietta escribió algo en su libreta. Intenté ver qué, pero el ángulo no daba."
            C "¿Sabes por qué me pareces interesante?"
            P "No. Pero sospecho que me lo vas a decir."
            C "Porque no tienes historia aquí todavía. Eres el único en todo el campus que todavía no es nada."
            P "Eso es o un insulto muy sofisticado o el cumplido más raro que me han hecho."
            C "Es una observación."
            P "Ah. Peor."

        "Preguntarle cómo consiguió tu número.":
            P "Antes que nada — ¿cómo conseguiste mi número?"
            C "La isla es pequeña."
            P "Eso no responde la pregunta."
            C "No."
            "Decidí dejarlo pasar."
            P "Bien. ¿Para qué me buscabas?"
            C "Eres nuevo e interesante. Quería saber por qué."

    P "Los cinco minutos ya pasaron."
    C "¿Te vas?"
    P "Todavía no."

    "Fin del Acto 1 — Ruta C (Henrietta)."
    return


    # Finaliza el juego:

    return
