import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia

# Inicializar el motor de texto a voz
def transformar_audio_en_texto():
    # almacenar recognizer en variable
    r=sr.Recognizer()
    # configurar el microfono
    with sr.Microphone() as origen:
        # tiempo de espera
        r.pause_threshold=0.8
        # informar que comenzo la grabacion
        print("Ya puedes hablar")
        # guardar el audio en una variable
        audio=r.listen(origen)

        try:
            # buscar en google
            pedido = r.recognize_google(audio, language="es-ar")

            # prueba de reconocimiento de voz
            print("Dijiste: " + pedido)

            # devolver pedido
            return pedido

        # en caso de error
        except sr.UnknownValueError:
            # prueba de reconocimiento de voz
            print("Ups, no entendi")
            # devolver error
            return "sigo esperando"
        except sr.RequestError:
            # prueba de reconocimiento de voz
            print("Ups, no hay servicio")
            # devolver error
            return "sigo esperando"
        except:
            # prueba de reconocimiento de voz
            print("Ups, algo ha salido mal")
            # devolver error
            return "sigo esperando"

# funcion para que el asistente hable
def hablar(mensaje):
    # encender el motor
    engine=pyttsx3.init()
    # configurar velocidad de la voz
    engine.setProperty('rate', 150)
    # configurar volumen (valor entre 0 y 1)
    engine.setProperty('volume', 1)
    # pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

# Informar el día de la semana
def pedir_dia():

    # crear variable con datos del dia
    dia = datetime.datetime.today()
    print(dia)

    # crear variable para el dia de la semana
    dia_semana = dia.weekday()
    print(dia_semana)

    # Diccionario con nombre de dias
    calendario = {0: 'Lunes',
                  1: 'Martes',
                  2: 'Miércoles',
                  3: 'Jueves',
                  4: 'Viernes',
                  5: 'Sábado',
                  6: 'Domingo'}

    hablar(f'Hoy es {calendario[dia_semana]}')
# Informar la hora
def pedir_hora():
    # crea variable con datos de la hora
    hora = datetime.datetime.now()
    hora = f'En este momento son las {hora.hour} horas con {hora.minute} minutos'
    # decir la hora
    hablar(hora)

# Saludo Inicial
def saludo_inicial():

    # crear variable con datos de hora
    hora = datetime.datetime.now()
    if hora.hour < 6 or hora.hour > 20:
        momento = "Buenas noches"
    elif 6 <= hora.hour < 13:
        momento = "Buen día"
    else:
        momento = "Buenas tardes"

    hablar(f"{momento} soy tu asistente personal. Por favor, dime en qué te puedo ayudar")

# Funcion principal del asistente
def pedir_cosas():


    # activar el saludo inicial
    saludo_inicial()

    # variable de corte
    comenzar = True

    # loop principal
    while comenzar:

        # activar el micro y guardar el pedido en un string
        pedido = transformar_audio_en_texto().lower()

        # si el pedido contiene alguna de estas palabras, se ejecuta la accion
        if 'abrir youtube'  in pedido:
            hablar('Abriendo YouTube')
            webbrowser.open('https://www.youtube.com')
            continue
        elif 'abrir navegador' in pedido:
            hablar('Abriendo navegador')
            webbrowser.open('https://www.google.com')
            continue
        elif 'qué día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'qué hora es' in pedido:
            pedir_hora()
            continue
        elif 'busca en wikipedia' in pedido:
            hablar('Buscando eso en Wikipedia')
            pedido = pedido.replace('busca en wikipedia', '')
            resultado = wikipedia.summary(pedido, sentences=1)
            hablar('Wikipedia dice lo siguiente:')
            hablar(resultado)
            continue
        elif 'busca en internet' in pedido:
            hablar('Buscando eso en Internet')
            pedido = pedido.replace('busca en internet', '')
            pywhatkit.search(pedido)
            hablar('Esto es lo que he encontrado')
            continue
        elif 'reproduce' in pedido:
            hablar('Reproduciendo en YouTube')
            pedido = pedido.replace('reproduce', '')
            pywhatkit.playonyt(pedido) # reproduce en YouTube
            continue
        elif 'dime un chiste' in pedido:
            hablar('Claro, ahí va uno')
            chiste = pyjokes.get_joke('es', 'all')
            hablar(chiste)
            continue
        elif 'precio de las acciones' in pedido:
            accion = pedido.split('de')[-1].strip()
            cartera = {'apple': 'AAPL',
                       'amazon': 'AMZN',
                       'google': 'GOOGL',
                       'microsoft': 'MSFT',
                       'facebook': 'META',
                       'tesla': 'TSLA'}
            try:
                accion_buscada = cartera[accion] # obtengo el ticker
                accion_buscada = yf.Ticker(accion_buscada) # obtengo la accion
                precio_actual = accion_buscada.info['regularMarketPrice'] # obtengo el precio
                hablar(f'El precio de las acciones de {accion} es {precio_actual} dólares')
                continue
            except KeyError:
                hablar(f'Lo siento, no tengo información sobre las acciones de {accion}')
                continue
        elif 'terminar' in pedido or 'chau' in pedido or 'adiós' in pedido:
            hablar('Gracias por utilizar el asistente. Hasta luego.')
            break
pedir_cosas()