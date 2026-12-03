"""Genera guiones/v13.json y sus Shorts (s49, s50, s51)."""
import json

V = "verde"; R = "rojo"; O = "oro"


def card(val, lbl, color=None, w=480, fs=42, s=None):
    c = {"val": val, "lbl": lbl, "ico": "", "w": w, "fs": fs, "sub": ""}
    if color: c["color"] = color
    if s is not None: c["s"] = s
    return c


def esc(v, texto, b, gap=26):
    return {"v": v, "texto": texto, "vis": {"t": "h", "b": b, "gap": gap}}


ALC = [20, 34, 28, 44, 37, 54, 47, 64]

escenas = [
    esc("v13_gancho",
        "Dos personas miran el mismo gráfico. Una ve una tendencia clara y sabe dónde comprar. La otra solo ve rayas que suben y bajan, y entra donde le da la corazonada. La diferencia no es un indicador secreto. Es saber leer los máximos y los mínimos. Y hoy lo aprendes paso a paso.",
        [{"emoji": "👀", "fs": 110, "s": 0},
         {"row": [{"col": [{"pill": "✅ LEE LA ESTRUCTURA", "color": V}, {"ruta": {"pts": ALC, "lineas": [[37, "COMPRA AQUÍ", V, 1]], "w": 520, "h": 230, "color": V}}], "w": 560, "s": 1},
                  {"col": [{"pill": "🎲 CORAZONADA", "color": R}, {"ruta": {"pts": [40, 52, 38, 50, 44, 58, 41, 49], "w": 520, "h": 230, "color": R}}], "w": 560, "s": 2}], "gap": 40},
         {"h2": "La clave: <span class='oro'>máximos y mínimos</span>", "s": 4, "fs": 58}]),
    {"v": "intro", "texto": ""},
    esc("v13_marca",
        "Bienvenido a JulianVal.fx. Este es el video trece de la serie, y seguimos en el módulo dos, estructura de mercado. En el video anterior viste las tendencias. Hoy vas a aprender a marcar los puntos que forman esas tendencias, porque todo lo que viene después, incluido SMC, se construye sobre esto.",
        [{"logo": 1, "h": 260},
         {"cards": [card("Estructura de mercado", "Módulo 2", w=520, fs=50), card("#13", "Video", O, w=300, fs=50)], "s": 1},
         {"p": "Hoy: <b class='oro'>máximos y mínimos</b> · la base de SMC", "s": 3}]),
    esc("v13_que_es",
        "Primero, ¿qué es un máximo y qué es un mínimo? Un máximo es el punto más alto que alcanza el precio antes de darse la vuelta y bajar. Un mínimo es el punto más bajo antes de darse la vuelta y subir. Son los picos y los valles del gráfico, como las montañas y los valles de un paisaje.",
        [{"pill": "¿QUÉ SON?", "s": 0},
         {"ruta": {"pts": [30, 52, 36, 58, 40], "lineas": [[58, "MÁXIMO · PICO", R, 1], [36, "MÍNIMO · VALLE", V, 2]], "w": 1000, "h": 320, "color": O}},
         {"p": "⛰️ Picos y valles del gráfico", "s": 3}]),
    esc("v13_giro",
        "La palabra clave es giro. No cualquier punto alto es un máximo. Es un máximo porque el precio llegó ahí y se devolvió. En inglés se les llama swing high y swing low, puntos de giro. Si el precio sigue subiendo sin devolverse, todavía no hay máximo marcado.",
        [{"pill": "🔄 PUNTOS DE GIRO", "s": 0},
         {"row": [{"pill": "SWING HIGH · MÁXIMO"}, {"pill": "SWING LOW · MÍNIMO"}], "s": 2, "gap": 16},
         {"h2": "Es máximo <span class='oro'>porque se devolvió</span>", "s": 1, "fs": 56},
         {"p": "Si sigue subiendo, <b class='oro'>todavía no hay máximo</b>", "s": 3}]),
    esc("v13_tres_velas",
        "¿Cómo lo marcas sin enredarte? Usa la regla de las tres velas. Un máximo es una vela cuyo punto más alto supera al de la vela de la izquierda y al de la vela de la derecha. Un mínimo es al revés, una vela con el punto más bajo que sus dos vecinas. Es simple y te sirve en cualquier temporalidad.",
        [{"pill": "📏 LA REGLA DE LAS 3 VELAS", "s": 0},
         {"row": [{"col": [{"pill": "MÁXIMO", "color": R}, {"velas": {"v": [[10, 14, 15, 9], [14, 18, 20, 13], [18, 15, 18.5, 14]], "w": 360, "h": 260, "resaltar": 1}}], "w": 420, "s": 1},
                  {"col": [{"pill": "MÍNIMO", "color": V}, {"velas": {"v": [[18, 14, 19, 13], [14, 11, 15, 8], [11, 15, 16, 10.5]], "w": 360, "h": 260, "resaltar": 1}}], "w": 420, "s": 2}], "gap": 80},
         {"p": "Funciona en <b class='oro'>cualquier temporalidad</b>", "s": 3}]),
    esc("v13_relevantes",
        "Pero ojo, con esa regla vas a encontrar muchísimos puntos. No todos importan. Los máximos y mínimos relevantes son los que provocaron un movimiento claro. Si después de un mínimo el precio subió con fuerza y rompió algo, ese mínimo es importante. Las pequeñas ondas en el medio son ruido.",
        [{"pill": "⚠️ NO TODOS IMPORTAN", "s": 0, "color": R},
         {"cards": [card("Provocaron un movimiento claro", "Relevantes", V, w=560, fs=40, s=2), card("Ondas pequeñas en el medio", "Ruido", R, w=520, fs=40, s=4)]},
         {"ruta": {"pts": [20, 26, 23, 27, 22, 50, 46, 64], "lineas": [[22, "MÍNIMO RELEVANTE", V, 3]], "w": 1000, "h": 260, "color": O}, "s": 1}]),
    esc("v13_impulso",
        "Para separar lo importante del ruido, piensa en impulsos y retrocesos. Un impulso es un movimiento fuerte, con velas grandes, a favor de la tendencia. Un retroceso es la pausa, más lento, en contra. Los máximos y mínimos que vale la pena marcar están al final de cada impulso y al final de cada retroceso.",
        [{"pill": "IMPULSO vs RETROCESO", "s": 0},
         {"cards": [card("Fuerte · velas grandes", "🚀 Impulso", V, w=480, s=1), card("Lento · en contra", "⏸️ Retroceso", O, w=480, s=2)]},
         {"ruta": {"pts": [20, 70, 40, 90, 60, 110], "lineas": [[70, "FIN DEL IMPULSO", V, 3], [40, "FIN DEL RETROCESO", O, 3]], "w": 1000, "h": 280, "color": V}, "s": 3}]),
    esc("v13_etiquetas",
        "Ahora le ponemos nombre a cada punto, comparándolo con el anterior del mismo tipo. Si un máximo es más alto que el máximo anterior, es un máximo más alto. Si es más bajo, es un máximo más bajo. Y lo mismo con los mínimos. Con eso tienes cuatro etiquetas, y con esas cuatro lees cualquier gráfico.",
        [{"pill": "🏷️ LAS 4 ETIQUETAS", "s": 0},
         {"cards": [card("HH", "Máximo más alto", V, w=300, fs=64, s=1), card("LH", "Máximo más bajo", R, w=300, fs=64, s=2),
                    card("HL", "Mínimo más alto", V, w=300, fs=64, s=3), card("LL", "Mínimo más bajo", R, w=300, fs=64, s=3)], "gap": 24},
         {"p": "Siempre comparas con <b class='oro'>el anterior del mismo tipo</b>", "s": 4}]),
    esc("v13_alcista",
        "Así se ve una estructura alcista. Mínimo, máximo más alto, mínimo más alto, máximo más alto otra vez. Escalones que suben. Mientras se repita ese patrón, la estructura está sana y los compradores tienen el control.",
        [{"pill": "📈 ESTRUCTURA ALCISTA", "s": 0, "color": V},
         {"ruta": {"pts": ALC, "lineas": [[44, "HH", V, 1], [37, "HL", O, 1], [64, "HH", V, 2]], "w": 1000, "h": 340, "color": V}},
         {"p": "Escalones que suben · <b class='verde'>mandan los compradores</b>", "s": 2}]),
    esc("v13_bajista",
        "Y una estructura bajista es el espejo. Máximo más bajo, mínimo más bajo, rebote que no alcanza el máximo anterior, y otra caída. Escalones que bajan. Aquí los vendedores tienen el control.",
        [{"pill": "📉 ESTRUCTURA BAJISTA", "s": 0, "color": R},
         {"ruta": {"pts": [64, 50, 57, 40, 47, 30, 37, 20], "lineas": [[57, "LH", O, 1], [40, "LL", R, 1], [30, "LL", R, 2]], "w": 1000, "h": 340, "color": R}},
         {"p": "Escalones que bajan · <b class='rojo'>mandan los vendedores</b>", "s": 2}]),
    esc("v13_quien_manda",
        "¿Y para qué sirve todo esto? Los máximos y los mínimos te dicen quién tiene el control. Cuando los compradores logran empujar el precio a un máximo nuevo, y los vendedores no logran romper el mínimo anterior, mandan los compradores. Cuando pasa al revés, mandan los vendedores. Tú no tienes que adivinar nada, solo leer quién va ganando la pelea.",
        [{"pill": "🥊 ¿QUIÉN VA GANANDO?", "s": 0},
         {"cards": [card("Nuevo máximo + mínimo respetado", "Mandan los compradores", V, w=560, fs=38, s=2), card("Nuevo mínimo + máximo respetado", "Mandan los vendedores", R, w=560, fs=38, s=3)]},
         {"h2": "No adivines: <span class='oro'>lee la pelea</span>", "s": 4, "fs": 56}]),
    esc("v13_protegido",
        "Hay un punto que vale oro, el mínimo protegido. En una tendencia alcista, es el mínimo que dio origen al último máximo más alto. Mientras ese mínimo no se rompa, la tendencia sigue viva. Por eso los profesionales ponen el stop loss debajo de él, y no en cualquier lado.",
        [{"pill": "🛡️ EL MÍNIMO PROTEGIDO", "s": 0, "color": O},
         {"ruta": {"pts": [20, 36, 28, 48, 38, 62], "lineas": [[38, "MÍNIMO PROTEGIDO", O, 1], [34, "STOP LOSS DEBAJO", R, 3]], "w": 1000, "h": 340, "color": V}},
         {"p": "Si no se rompe, <b class='verde'>la tendencia sigue viva</b>", "s": 2}]),
    esc("v13_maximo_protegido",
        "En una tendencia bajista es al revés. El máximo protegido es el que dio origen al último mínimo más bajo. Si el precio lo rompe hacia arriba, los vendedores perdieron el control.",
        [{"pill": "🛡️ EL MÁXIMO PROTEGIDO", "s": 0, "color": O},
         {"ruta": {"pts": [64, 48, 56, 38, 46, 24], "lineas": [[46, "MÁXIMO PROTEGIDO", O, 1]], "w": 1000, "h": 320, "color": R}},
         {"p": "Si lo rompe hacia arriba, <b class='rojo'>los vendedores perdieron el control</b>", "s": 2}]),
    esc("v13_cierre_vela",
        "Ahora, ¿qué cuenta como ruptura? Aquí se equivoca mucha gente. Una mecha que pasa un poquito por encima de un máximo no es una ruptura confirmada. Para mí, la ruptura cuenta cuando una vela cierra con el cuerpo más allá del nivel. Una mecha que pasa y se devuelve muchas veces es una trampa para sacar a los demás.",
        [{"pill": "¿QUÉ CUENTA COMO RUPTURA?", "s": 0},
         {"row": [{"col": [{"pill": "❌ SOLO MECHA", "color": R}, {"velas": {"v": [[10, 14, 15, 9], [14, 13, 20, 12.5], [13, 11, 14, 10]], "w": 360, "h": 250, "zona": [17.8, 18.2]}}], "w": 420, "s": 2},
                  {"col": [{"pill": "✅ CIERRE CON CUERPO", "color": V}, {"velas": {"v": [[10, 14, 15, 9], [14, 20, 21, 13.5], [20, 22, 23, 19]], "w": 360, "h": 250, "zona": [17.8, 18.2]}}], "w": 420, "s": 3}], "gap": 80},
         {"p": "Mecha que pasa y se devuelve = <b class='rojo'>posible trampa</b>", "s": 4}]),
    esc("v13_ruptura_tipos",
        "Y cuando la ruptura es con cuerpo, puede significar dos cosas. Si rompe a favor de la tendencia, por ejemplo un nuevo máximo en una alcista, la tendencia continúa. Si rompe en contra, por ejemplo el mínimo protegido, es una señal de posible cambio. En SMC a estas rupturas se les llama BOS y CHoCH, y les dedico los videos dieciocho y diecinueve.",
        [{"pill": "2 TIPOS DE RUPTURA", "s": 0},
         {"cards": [card("La tendencia continúa", "A favor", V, w=520, s=1), card("Posible cambio", "Rompe el protegido", R, w=520, s=2)]},
         {"row": [{"pill": "BOS · VIDEO #18"}, {"pill": "CHoCH · VIDEO #19"}], "s": 3, "gap": 16}]),
    esc("v13_ejemplo",
        "Veamos un ejemplo con el euro dólar en una hora. El precio hace un mínimo en uno punto cero ochocientos, sube a uno punto cero ochocientos cincuenta, retrocede a uno punto cero ochocientos veinte y sube a uno punto cero ochocientos noventa. Ese retroceso hizo un mínimo más alto, y el nuevo máximo cerró por encima del anterior. Estructura alcista. El mínimo protegido ahora es uno punto cero ochocientos veinte.",
        [{"pill": "💶 EJEMPLO EURUSD · H1", "s": 0},
         {"ruta": {"pts": [1.0800, 1.0850, 1.0820, 1.0890], "lineas": [[1.0850, "MÁXIMO 1.0850", O, 1], [1.0820, "HL · PROTEGIDO 1.0820", V, 2], [1.0890, "HH 1.0890", V, 3]], "w": 1000, "h": 360, "color": V}, "s": 1},
         {"p": "Estructura <b class='verde'>alcista</b> · protegido en <b class='oro'>1.0820</b>", "s": 4}]),
    esc("v13_ejemplo_plan",
        "¿Qué haces con esa lectura? No compras en uno punto cero ochocientos noventa, en todo el máximo. Esperas un retroceso hacia una zona interesante, y pones el stop debajo de uno punto cero ochocientos veinte. Así tu riesgo está protegido por la propia estructura. Y si el precio rompe ese mínimo con cuerpo, ya no buscas compras.",
        [{"pill": "🧭 ¿QUÉ HAGO CON ESTO?", "s": 0},
         {"chk": [[0, "No compres en todo el máximo", "x"], [1, "Espera el retroceso", "num"], [1, "Stop debajo del mínimo protegido", "num"], [3, "Si lo rompe con cuerpo, ya no compras", "num"]], "fs": 42}]),
    esc("v13_venta",
        "Y en una venta es el espejo. Si el oro hace un máximo más bajo y luego un mínimo más bajo, no buscas compras porque ya bajó mucho. Esperas un rebote, vendes, y pones el stop encima del máximo protegido. Si el precio cierra con cuerpo por encima de ese máximo, la idea de venta se cancela.",
        [{"pill": "🥇 Y EN UNA VENTA, EL ESPEJO", "s": 0},
         {"ruta": {"pts": [64, 48, 56, 36, 46, 28], "lineas": [[56, "LH · MÁXIMO PROTEGIDO", O, 1], [60, "STOP ENCIMA", R, 2], [46, "VENTA EN EL REBOTE", R, 2]], "w": 1000, "h": 320, "color": R}},
         {"p": "Cierra con cuerpo encima → <b class='oro'>se cancela la venta</b>", "s": 3}]),
    esc("v13_temporalidad",
        "Recuerda lo que vimos de temporalidades. Un máximo en cuatro horas pesa mucho más que uno en cinco minutos. Por eso marca primero la estructura en cuatro horas o en una hora, y solo después baja a temporalidades menores. Si marcas en un minuto, vas a ver estructura cambiando cada rato y te vas a volver loco.",
        [{"pill": "⏱️ NO TODOS PESAN IGUAL", "s": 0},
         {"cards": [card("Pesa mucho", "Máximo en H4", V, w=440, fs=48, s=1), card("Pesa poco", "Máximo en M5", R, w=440, fs=48, s=1)]},
         {"p": "Marca primero <b class='oro'>H4 y H1</b> · luego baja", "s": 2},
         {"p": "En M1 la estructura cambia cada rato 🤯", "s": 3}]),
    esc("v13_como_marcar",
        "Te dejo mi forma de marcar en MetaTrader. Aleja el gráfico. Busca el giro más claro de la izquierda. Marca con una línea horizontal cada máximo y cada mínimo relevante. Escribe encima HH, HL, LH o LL. Y borra lo que sobre. Menos líneas es más claridad.",
        [{"pill": "✏️ CÓMO MARCO EN MT5", "s": 0},
         {"chk": [[1, "Aleja el gráfico", "num"], [2, "Busca el giro más claro de la izquierda", "num"], [3, "Línea en cada máximo y mínimo relevante", "num"], [4, "Escribe HH · HL · LH · LL", "num"], [5, "Borra lo que sobre", "num"]], "fs": 42},
         {"pill": "MENOS LÍNEAS = MÁS CLARIDAD", "s": 6, "color": O}]),
    esc("v13_lateral",
        "¿Y si los máximos y mínimos no son ni más altos ni más bajos? Si los máximos quedan más o menos al mismo nivel y los mínimos también, el mercado está en rango. No hay estructura clara. Ahí lo mejor, si estás empezando, es esperar a que rompa con cuerpo por arriba o por abajo.",
        [{"pill": "↔️ SIN ESTRUCTURA CLARA", "s": 0},
         {"ruta": {"pts": [40, 56, 42, 57, 41, 55, 42], "lineas": [[57, "MÁXIMOS IGUALES", R, 1], [41, "MÍNIMOS IGUALES", V, 1]], "w": 1000, "h": 300, "color": O}},
         {"p": "Rango → <b class='oro'>espera la ruptura con cuerpo</b>", "s": 2}]),
    esc("v13_errores",
        "Los errores más comunes son cuatro. Marcar cada pequeña onda y llenar el gráfico de líneas. Tomar una mecha como si fuera una ruptura. Marcar solo en temporalidades muy bajas. Y poner el stop en un número redondo cualquiera, en vez de detrás de un mínimo o un máximo relevante.",
        [{"pill": "ERRORES COMUNES", "s": 0, "color": R},
         {"chk": [[1, "Marcar cada pequeña onda", "x"], [2, "Tomar una mecha como ruptura", "x"], [3, "Marcar solo en M1 o M5", "x"], [4, "Stop en un número cualquiera", "x"]], "fs": 42}]),
    esc("v13_comentarios",
        "Cuéntame en los comentarios. En el oro, en cuatro horas, ¿el último mínimo relevante fue un mínimo más alto o un mínimo más bajo que el anterior? Escríbeme HL o LL, y vamos a ver cómo lo estás leyendo.",
        [{"emoji": "💬"},
         {"h2": "<span class='oro'>ORO</span> en H4: ¿el último mínimo fue…?", "s": 1, "fs": 60},
         {"row": [{"pill": "HL · MÁS ALTO", "color": V}, {"pill": "LL · MÁS BAJO", "color": R}], "s": 2, "gap": 16}]),
    esc("v13_ejercicio",
        "Tu ejercicio en demo. Abre el oro en cuatro horas. Marca los últimos seis máximos y mínimos relevantes. Ponle a cada uno su etiqueta. Encuentra el mínimo o el máximo protegido. Y escribe qué pasaría con la estructura si el precio lo rompe con cuerpo.",
        [{"pill": "📝 EJERCICIO EN DEMO", "s": 0},
         {"chk": [[1, "Oro en H4", "num"], [2, "Marca 6 máximos y mínimos relevantes", "num"], [3, "Etiqueta: HH · HL · LH · LL", "num"], [4, "Encuentra el protegido", "num"], [5, "¿Qué pasa si se rompe con cuerpo?", "num"]], "fs": 42}]),
    esc("v13_resumen",
        "Resumamos. Un máximo o un mínimo es un punto de giro. Marca solo los relevantes, al final de cada impulso y de cada retroceso. Compara cada uno con el anterior y ponle su etiqueta. Cuida el mínimo o el máximo protegido. Y una ruptura cuenta cuando la vela cierra con cuerpo, no con una mecha.",
        [{"pill": "RESUMEN", "s": 0},
         {"chk": [[1, "Máximo o mínimo = <b class='oro'>punto de giro</b>"], [2, "Solo los relevantes"], [3, "Etiqueta: HH · HL · LH · LL"], [4, "Cuida el <b class='oro'>protegido</b>"], [5, "Ruptura = <b class='verde'>cierre con cuerpo</b>"]], "fs": 40, "gap": 16}]),
    esc("v13_cierre",
        "En el siguiente video vamos a ver soportes y resistencias, y por qué es mejor pensar en zonas y no en líneas exactas. Suscríbete y activa la campanita para no perderte la serie. Y si estás empezando, te tengo un regalo. La guía gratis con los cinco errores que hacen perder a todo principiante. Escanea el código o entra al enlace de la descripción, y escríbeme la palabra regalo. Nos vemos en el próximo video.",
        [{"pill": "SIGUIENTE VIDEO", "s": 0},
         {"cards": [{"val": "#14 · Soportes y resistencias <span class='oro'>vs zonas</span>", "lbl": "", "ico": "", "w": 1200, "fs": 44, "sub": ""}], "s": 0},
         {"row": [{"col": [{"pill": "▶ SUSCRÍBETE", "st": "background:#EF4444;border-color:#EF4444;color:#fff"}, {"pill": "🔔 ACTIVA LA CAMPANITA"}], "w": 560, "s": 1}, {"qr": 1, "s": 2, "tam": 210}], "gap": 50},
         {"p": "Contenido educativo, no es asesoría financiera. El trading implica riesgo.", "fs": 22}]),
    {"v": "outro", "texto": ""},
]

v13 = {"id": "v13", "formato": "horizontal", "titulo": "Máximos y mínimos: cómo leer la estructura", "escenas": escenas}
json.dump(v13, open("guiones/v13.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def short(i, titulo, escs):
    d = {"id": i, "formato": "vertical", "titulo": titulo, "desde": "v13", "escenas": escs}
    json.dump(d, open(f"guiones/{i}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


CTA = lambda i: {"v": f"{i}_cta", "texto": "Mira el video completo en mi canal. Y sígueme para más.", "vis": {"t": "cta"}}

short("s49", "¿Esa mecha rompió el máximo? 🕯️ NO siempre #trading #shorts", [
    {"v": "s49_a", "texto": "Esa mecha no rompió nada.", "vis": {"t": "gancho", "emoji": "🕯️", "titulo": "Esa mecha <span class='rojo'>no rompió</span> nada"}},
    {"v": "s49_b", "texto": "Si la vela pasa el máximo solo con la mecha y se devuelve, no es ruptura. Muchas veces es una trampa para sacar a los demás.",
     "vis": {"t": "velas", "pill": "❌ SOLO MECHA", "velas": [[10, 14, 15, 9], [14, 13, 20, 12.5], [13, 11, 14, 10]], "zona": [17.8, 18.2], "w": 760, "h": 620, "sub": "Pasa y se devuelve = trampa", "s_sub": 1}},
    {"v": "s49_x", "texto": "Primero barren a los que entraron con la mecha, y después el precio se va para el otro lado.", "vis": {"t": "texto", "emoji": "🪤", "titulo": "Primero <span class='rojo'>barren</span>, luego se van"}},
    {"v": "s49_c", "texto": "La ruptura cuenta cuando la vela cierra con el cuerpo por encima.", "vis": {"t": "texto", "emoji": "✅", "titulo": "Cuenta el <span class='oro'>cierre con cuerpo</span>"}},
    CTA("s49"),
])

short("s50", "Dónde poner el STOP LOSS (no en cualquier número) 🛡️ #trading #shorts", [
    {"v": "s50_a", "texto": "Tu stop loss no va en un número cualquiera.", "vis": {"t": "gancho", "emoji": "🛡️", "titulo": "Tu stop <span class='rojo'>no va</span> en cualquier número"}},
    {"v": "s50_b", "texto": "En tendencia alcista, búscalo debajo del mínimo que dio origen al último máximo. Se llama mínimo protegido.",
     "vis": {"t": "ruta", "pts": [20, 36, 28, 48, 38, 62], "lineas": [[38, "MÍNIMO PROTEGIDO", "oro", 0], [34, "STOP LOSS DEBAJO", "rojo", 1]], "color": "verde", "sub": "Mínimo protegido", "s_sub": 0}},
    {"v": "s50_x", "texto": "Si lo pones en un número redondo cualquiera, el precio te saca con un simple retroceso, y después sigue a tu favor.", "vis": {"t": "texto", "emoji": "😤", "titulo": "Número cualquiera = <span class='rojo'>te sacan</span>"}},
    {"v": "s50_c", "texto": "Mientras no se rompa, la tendencia sigue viva.", "vis": {"t": "texto", "emoji": "📈", "titulo": "Si no se rompe, <span class='verde'>sigue viva</span>"}},
    CTA("s50"),
])

short("s51", "HH, HL, LH, LL: lee cualquier gráfico en 30 segundos 📊 #trading #shorts", [
    {"v": "s51_a", "texto": "Cuatro letras para leer cualquier gráfico.", "vis": {"t": "gancho", "emoji": "📊", "titulo": "<span class='oro'>4 etiquetas</span> para leer cualquier gráfico"}},
    {"v": "s51_b", "texto": "Máximos y mínimos más altos: alcista. Máximos y mínimos más bajos: bajista.",
     "vis": {"t": "vs", "a": ["📈", "Alcista", "HH · HL", "verde"], "b": ["📉", "Bajista", "LH · LL", "rojo"], "s_a": 0, "s_b": 1}},
    {"v": "s51_x", "texto": "Compara siempre cada máximo con el máximo anterior, y cada mínimo con el mínimo anterior.", "vis": {"t": "texto", "emoji": "🔎", "titulo": "Compara con <span class='oro'>el anterior</span>"}},
    {"v": "s51_c", "texto": "Y si quedan al mismo nivel, es rango. Ahí, mejor espera.", "vis": {"t": "texto", "emoji": "↔️", "titulo": "Al mismo nivel = <span class='oro'>rango</span>"}},
    CTA("s51"),
])
print("ok")
