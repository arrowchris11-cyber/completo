import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import random
import json
import os
import uuid

# ══════════════════════════════════════════════════════════
#  RUTAS DE GUARDADO
# ══════════════════════════════════════════════════════════
BASE_DIR      = os.path.dirname(os.path.abspath(__file__))
DB_BASE_FILE  = os.path.join(BASE_DIR, "fm_base.json")
SAVE_FILE     = os.path.join(BASE_DIR, "fm_partida.json")

# ══════════════════════════════════════════════════════════
#  COLORES Y FUENTES
# ══════════════════════════════════════════════════════════
DARK    = "#0d1117"
PANEL   = "#161b22"
PANEL2  = "#21262d"
ACCENT  = "#1f6feb"
GREEN   = "#3fb950"
RED     = "#f85149"
YELLOW  = "#d29922"
GOLD    = "#e3b341"
WHITE   = "#e6edf3"
GRAY    = "#8b949e"
GRASS1  = "#2d6a2d"
GRASS2  = "#245224"
LINE    = "#58a058"

FT   = ("Consolas", 18, "bold")
FM   = ("Consolas", 11)
FS   = ("Consolas", 9)
FB   = ("Consolas", 26, "bold")

POSICIONES   = ["PO","LATI","LATD","DFC","MEDD","MEDO","MI","MD","EXI","EXD","DC"]
NIVELES_REP  = ["Regional", "Nacional", "Continental", "Mundial"]

# ══════════════════════════════════════════════════════════
#  CONTINENTES Y LIGAS DEFAULT
# ══════════════════════════════════════════════════════════
# Estructura: continente -> lista de ligas
CONTINENTES_DEFAULT = {
    "Europa 🌍": [
        "Premier League 🏴󠁧󠁢󠁥󠁮󠁧󠁿",
        "La Liga 🇪🇸",
        "Serie A 🇮🇹",
        "Bundesliga 🇩🇪",
        "Ligue 1 🇫🇷",
    ],
    "América del Sur 🌎": [
        "Liga Profesional 🇦🇷",
        "Brasileirão 🇧🇷",
    ],
    "América del Norte 🌎": [
        "MLS 🇺🇸",
    ],
    "Asia 🌏": [
        "J-League 🇯🇵",
    ],
}

LIGAS_DEFAULT = {
    "Premier League 🏴󠁧󠁢󠁥󠁮󠁧󠁿": [
        {"nombre":"Manchester City","media":90},{"nombre":"Arsenal","media":88},
        {"nombre":"Liverpool","media":87},{"nombre":"Chelsea","media":84},
        {"nombre":"Manchester United","media":83},{"nombre":"Tottenham","media":82},
        {"nombre":"Newcastle","media":81},{"nombre":"Aston Villa","media":80},
        {"nombre":"Brighton","media":79},{"nombre":"West Ham","media":78},
        {"nombre":"Crystal Palace","media":77},{"nombre":"Fulham","media":76},
        {"nombre":"Wolves","media":75},{"nombre":"Everton","media":74},
        {"nombre":"Brentford","media":74},{"nombre":"Nottingham Forest","media":73},
        {"nombre":"Bournemouth","media":73},{"nombre":"Burnley","media":72},
        {"nombre":"Sheffield United","media":71},{"nombre":"Luton Town","media":70},
    ],
    "La Liga 🇪🇸": [
        {"nombre":"Real Madrid","media":94},{"nombre":"Barcelona","media":91},
        {"nombre":"Atlético Madrid","media":87},{"nombre":"Sevilla","media":83},
        {"nombre":"Real Sociedad","media":82},{"nombre":"Villarreal","media":81},
        {"nombre":"Athletic Club","media":80},{"nombre":"Valencia","media":79},
        {"nombre":"Betis","media":79},{"nombre":"Osasuna","media":76},
        {"nombre":"Celta Vigo","media":75},{"nombre":"Getafe","media":74},
        {"nombre":"Rayo Vallecano","media":73},{"nombre":"Mallorca","media":72},
        {"nombre":"Las Palmas","media":71},{"nombre":"Alaves","media":70},
        {"nombre":"Girona","media":79},{"nombre":"Almería","media":68},
        {"nombre":"Granada","media":67},{"nombre":"Cádiz","media":66},
    ],
    "Serie A 🇮🇹": [
        {"nombre":"Inter","media":90},{"nombre":"AC Milan","media":88},
        {"nombre":"Juventus","media":87},{"nombre":"Napoli","media":85},
        {"nombre":"Roma","media":83},{"nombre":"Lazio","media":82},
        {"nombre":"Fiorentina","media":80},{"nombre":"Atalanta","media":81},
        {"nombre":"Torino","media":76},{"nombre":"Bologna","media":75},
        {"nombre":"Udinese","media":73},{"nombre":"Sassuolo","media":72},
        {"nombre":"Monza","media":71},{"nombre":"Empoli","media":70},
        {"nombre":"Lecce","media":69},{"nombre":"Frosinone","media":68},
        {"nombre":"Verona","media":72},{"nombre":"Genoa","media":70},
        {"nombre":"Salernitana","media":67},{"nombre":"Cagliari","media":68},
    ],
    "Bundesliga 🇩🇪": [
        {"nombre":"Bayern München","media":93},{"nombre":"Borussia Dortmund","media":87},
        {"nombre":"RB Leipzig","media":85},{"nombre":"Bayer Leverkusen","media":84},
        {"nombre":"Union Berlin","media":78},{"nombre":"Freiburg","media":77},
        {"nombre":"Eintracht Frankfurt","media":79},{"nombre":"Wolfsburg","media":76},
        {"nombre":"Borussia M'gladbach","media":75},{"nombre":"Mainz","media":74},
        {"nombre":"Hoffenheim","media":73},{"nombre":"Werder Bremen","media":73},
        {"nombre":"Augsburg","media":72},{"nombre":"Stuttgart","media":76},
        {"nombre":"Köln","media":71},{"nombre":"Bochum","media":70},
        {"nombre":"Darmstadt","media":69},{"nombre":"Heidenheim","media":70},
    ],
    "Ligue 1 🇫🇷": [
        {"nombre":"PSG","media":93},{"nombre":"Monaco","media":83},
        {"nombre":"Lens","media":80},{"nombre":"Lille","media":80},
        {"nombre":"Marseille","media":82},{"nombre":"Rennes","media":78},
        {"nombre":"Nice","media":77},{"nombre":"Lyon","media":79},
        {"nombre":"Toulouse","media":73},{"nombre":"Reims","media":73},
        {"nombre":"Strasbourg","media":72},{"nombre":"Nantes","media":72},
        {"nombre":"Montpellier","media":71},{"nombre":"Brest","media":71},
        {"nombre":"Lorient","media":70},{"nombre":"Metz","media":69},
        {"nombre":"Le Havre","media":69},{"nombre":"Clermont","media":68},
    ],
    "Liga Profesional 🇦🇷": [
        {"nombre":"River Plate","media":84},{"nombre":"Boca Juniors","media":83},
        {"nombre":"Racing Club","media":79},{"nombre":"Independiente","media":77},
        {"nombre":"San Lorenzo","media":76},{"nombre":"Huracán","media":74},
        {"nombre":"Estudiantes","media":75},{"nombre":"Vélez Sársfield","media":74},
        {"nombre":"Talleres","media":73},{"nombre":"Defensa y Justicia","media":73},
        {"nombre":"Newell's Old Boys","media":72},{"nombre":"Rosario Central","media":72},
        {"nombre":"Lanús","media":71},{"nombre":"Banfield","media":70},
        {"nombre":"Colón","media":69},{"nombre":"Unión","media":69},
    ],
    "Brasileirão 🇧🇷": [
        {"nombre":"Flamengo","media":86},{"nombre":"Palmeiras","media":85},
        {"nombre":"Atlético Mineiro","media":83},{"nombre":"Fluminense","media":82},
        {"nombre":"Grêmio","media":80},{"nombre":"Internacional","media":79},
        {"nombre":"São Paulo","media":78},{"nombre":"Corinthians","media":78},
        {"nombre":"Santos","media":76},{"nombre":"Botafogo","media":75},
        {"nombre":"Vasco","media":74},{"nombre":"Bahia","media":73},
        {"nombre":"Fortaleza","media":73},{"nombre":"Athletico Paranaense","media":74},
        {"nombre":"América MG","media":71},{"nombre":"Goiás","media":70},
    ],
    "MLS 🇺🇸": [
        {"nombre":"LA Galaxy","media":78},{"nombre":"LAFC","media":80},
        {"nombre":"Inter Miami","media":82},{"nombre":"Seattle Sounders","media":77},
        {"nombre":"Portland Timbers","media":75},{"nombre":"Atlanta United","media":76},
        {"nombre":"New York City FC","media":76},{"nombre":"New England Revolution","media":74},
        {"nombre":"Philadelphia Union","media":75},{"nombre":"Columbus Crew","media":74},
        {"nombre":"Colorado Rapids","media":72},{"nombre":"Real Salt Lake","media":72},
    ],
    "J-League 🇯🇵": [
        {"nombre":"Vissel Kobe","media":75},{"nombre":"Yokohama F. Marinos","media":74},
        {"nombre":"Urawa Reds","media":73},{"nombre":"Gamba Osaka","media":72},
        {"nombre":"Kashima Antlers","media":73},{"nombre":"FC Tokyo","media":71},
        {"nombre":"Cerezo Osaka","media":70},{"nombre":"Kawasaki Frontale","media":74},
        {"nombre":"Nagoya Grampus","media":70},{"nombre":"Sanfrecce Hiroshima","media":71},
    ],
}

# ══════════════════════════════════════════════════════════
#  GENERACIÓN DE IDs
# ══════════════════════════════════════════════════════════
def gen_id():
    """Genera un ID único corto."""
    return str(uuid.uuid4())[:8]

def asegurar_id(obj, prefix=""):
    """Asegura que un dict tenga campo 'id'. Si ya existe, lo respeta."""
    if "id" not in obj or not obj["id"]:
        obj["id"] = prefix + gen_id()
    return obj["id"]

# ══════════════════════════════════════════════════════════
#  REPUTACIÓN DT RIVALES
# ══════════════════════════════════════════════════════════
NOMBRES_DT = [
    "Carlos Bianchi","Jorge Sampaoli","Marcelo Gallardo","Pep Guardiola",
    "Diego Simeone","Jürgen Klopp","José Mourinho","Antonio Conte",
    "Zinedine Zidane","Mauricio Pochettino","Erik ten Hag","Ancelotti",
    "Luis Enrique","Roberto De Zerbi","Xabi Alonso","Simone Inzaghi",
    "Thomas Tuchel","Brendan Rodgers","Oliver Glasner","Rúben Amorim",
    "Roger Schmidt","Nuno Espírito Santo","Quique Setién","Abel Ferreira",
    "Artur Jorge","Fernando Diniz","Eduardo Coudet","Martín Palermo",
]

def rep_aleatoria_dt(media_equipo):
    """Asigna reputación al DT rival según la media del equipo."""
    if media_equipo >= 88:
        return "Mundial"
    elif media_equipo >= 82:
        return "Continental"
    elif media_equipo >= 74:
        return "Nacional"
    else:
        return "Regional"

def crear_equipo_vacio(nombre, media):
    """Crea un equipo vacío con ID y DT rival generado."""
    nombre_dt  = random.choice(NOMBRES_DT)
    rep_dt     = rep_aleatoria_dt(media)
    return {
        "id":       gen_id(),
        "nombre":   nombre,
        "media":    media,
        "jugadores": [],
        "dt":       nombre_dt,
        "rep_dt":   rep_dt,
        "puntos": 0, "pj": 0, "gf": 0, "gc": 0,
    }

def migrar_bd(bd):
    """
    Migra BD existente: añade IDs faltantes a ligas/equipos/jugadores/DTs,
    añade fatiga a jugadores, añade rep_dt a equipos.
    NO borra ni modifica datos existentes salvo agregar campos nuevos.
    """
    changed = False

    # Mapa viejo (sin continentes) -> nuevo con continentes
    # Si la BD ya tiene "continentes" no hacer nada
    if "continentes" not in bd:
        # Construir mapa de ligas plano -> continente
        liga_a_continente = {}
        for cont, ligas_lista in CONTINENTES_DEFAULT.items():
            for liga in ligas_lista:
                liga_a_continente[liga] = cont

        # Mover ligas a estructura con continentes
        ligas_planas = bd.get("ligas", bd)  # compatibilidad con formato viejo
        if isinstance(ligas_planas, dict) and "continentes" not in ligas_planas:
            continentes_bd = {}
            ligas_en_bd    = {}
            for liga_nombre, equipos in ligas_planas.items():
                if liga_nombre == "continentes":
                    continue
                cont = liga_a_continente.get(liga_nombre, "Otras 🌐")
                if cont not in continentes_bd:
                    continentes_bd[cont] = []
                if liga_nombre not in continentes_bd[cont]:
                    continentes_bd[cont].append(liga_nombre)
                ligas_en_bd[liga_nombre] = equipos
            bd["continentes"] = continentes_bd
            bd["ligas"]       = ligas_en_bd
            changed = True

    # Agregar ligas default faltantes
    for cont, ligas_lista in CONTINENTES_DEFAULT.items():
        if cont not in bd["continentes"]:
            bd["continentes"][cont] = []
        for liga_nombre in ligas_lista:
            if liga_nombre not in bd["continentes"][cont]:
                bd["continentes"][cont].append(liga_nombre)
            if liga_nombre not in bd["ligas"]:
                bd["ligas"][liga_nombre] = [
                    crear_equipo_vacio(e["nombre"], e["media"])
                    for e in LIGAS_DEFAULT.get(liga_nombre, [])
                ]
                changed = True

    # Asegurar IDs y campos en equipos/jugadores
    for liga_nombre, equipos in bd["ligas"].items():
        for eq in equipos:
            if asegurar_id(eq, "eq_"):
                changed = True
            # DT con nombre y reputación
            if not eq.get("dt"):
                eq["dt"]     = random.choice(NOMBRES_DT)
                changed = True
            if not eq.get("rep_dt"):
                eq["rep_dt"] = rep_aleatoria_dt(eq.get("media", 75))
                changed = True
            # Jugadores
            for j in eq.get("jugadores", []):
                if asegurar_id(j, "jug_"):
                    changed = True
                # Fatiga: si no existe se inicializa en 100
                if "fatiga" not in j:
                    j["fatiga"] = 100
                    changed = True

    return bd, changed

# ══════════════════════════════════════════════════════════
#  PERSISTENCIA BD
# ══════════════════════════════════════════════════════════
def cargar_bd_base():
    if os.path.exists(DB_BASE_FILE):
        try:
            with open(DB_BASE_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
            # Soporte formato antiguo (dict plano sin "ligas"/"continentes")
            if "ligas" not in raw:
                raw = {"ligas": raw}
            bd, changed = migrar_bd(raw)
            if changed:
                guardar_bd_base_raw(bd)
            return bd
        except Exception as ex:
            messagebox.showerror("Error BD", f"No se pudo leer fm_base.json:\n{ex}\nSe usará BD nueva.")

    # Primera vez
    bd = {"continentes": {}, "ligas": {}}
    for cont, ligas_lista in CONTINENTES_DEFAULT.items():
        bd["continentes"][cont] = ligas_lista
        for liga_nombre in ligas_lista:
            bd["ligas"][liga_nombre] = [
                crear_equipo_vacio(e["nombre"], e["media"])
                for e in LIGAS_DEFAULT.get(liga_nombre, [])
            ]
    guardar_bd_base_raw(bd)
    return bd

def guardar_bd_base_raw(bd):
    try:
        with open(DB_BASE_FILE, "w", encoding="utf-8") as f:
            json.dump(bd, f, ensure_ascii=False, indent=2)
    except Exception as ex:
        messagebox.showerror("Error guardado", f"No se pudo guardar fm_base.json:\n{ex}")

def guardar_bd_base():
    guardar_bd_base_raw(bd_global)

# ── Accesos rápidos ────────────────────────────────────
bd_global = cargar_bd_base()          # dict con "continentes" y "ligas"
ligas     = bd_global["ligas"]        # alias plano: nombre_liga -> [equipos]
continentes = bd_global["continentes"]  # continente -> [nombres_liga]

# ══════════════════════════════════════════════════════════
#  GUARDADO DE PARTIDA
# ══════════════════════════════════════════════════════════
def guardar_partida_actual():
    e   = estado
    eq1 = e["equipo1"]
    if not eq1:
        return
    data = {
        "liga_actual":        e["liga_actual"],
        "equipo1_id":         eq1.get("id",""),
        "equipo1_nombre":     eq1["nombre"],
        "jornada":            e["jornada"],
        "temporada":          e["temporada"],
        "paciencia":          e["paciencia"],
        "nivel_dt":           e["nivel_dt"],
        "progreso_dt":        e["progreso_dt"],
        "nombre_dt":          e["nombre_dt"],
        "formacion":          e["formacion"],
        "historial":          e["historial"],
        "stats_equipos": {
            eq["nombre"]: {
                "puntos": eq["puntos"], "pj": eq["pj"],
                "gf": eq["gf"],        "gc": eq["gc"],
            }
            for eq in ligas.get(e["liga_actual"], [])
        },
        "titulares_ids":  [j["id"] if j else None for j in e["titulares"]],
        "suplentes_ids":  [j["id"] for j in e["suplentes"]],
    }
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as ex:
        messagebox.showerror("Error guardado", f"No se pudo guardar partida:\n{ex}")

def hay_partida_guardada():
    return os.path.exists(SAVE_FILE)

def cargar_partida_guardada():
    if not os.path.exists(SAVE_FILE):
        return False
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as ex:
        messagebox.showerror("Error", f"No se pudo leer partida:\n{ex}")
        return False

    liga = data.get("liga_actual")
    if liga not in ligas:
        messagebox.showerror("Error", f"Liga '{liga}' no encontrada.")
        return False

    equipos    = ligas[liga]
    eq1_id     = data.get("equipo1_id", "")
    eq1_nombre = data.get("equipo1_nombre", "")
    eq1 = (next((e for e in equipos if e.get("id") == eq1_id), None)
           or next((e for e in equipos if e["nombre"] == eq1_nombre), None))
    if not eq1:
        messagebox.showerror("Error", f"Equipo '{eq1_nombre}' no encontrado.")
        return False

    stats = data.get("stats_equipos", {})
    for eq in equipos:
        s = stats.get(eq["nombre"], {})
        eq["puntos"] = s.get("puntos", 0)
        eq["pj"]     = s.get("pj", 0)
        eq["gf"]     = s.get("gf", 0)
        eq["gc"]     = s.get("gc", 0)

    estado["liga_actual"]  = liga
    estado["equipo1"]      = eq1
    estado["jornada"]      = data.get("jornada", 0)
    estado["temporada"]    = data.get("temporada", 2025)
    estado["paciencia"]    = data.get("paciencia", 100)
    estado["nivel_dt"]     = "Regional"   # siempre inicia en Regional
    estado["progreso_dt"]  = data.get("progreso_dt", 0)
    estado["nombre_dt"]    = data.get("nombre_dt", "DT")
    estado["formacion"]    = data.get("formacion", "4-4-2")
    estado["historial"]    = data.get("historial", [])

    # Restaurar tácticas por ID
    todos_jug = eq1.get("jugadores", [])
    id_map    = {j["id"]: j for j in todos_jug if "id" in j}

    tit_ids = data.get("titulares_ids", [None]*11)
    sup_ids  = data.get("suplentes_ids", [])
    estado["titulares"] = [id_map.get(i) if i else None for i in tit_ids]
    if len(estado["titulares"]) != 11:
        estado["titulares"] = [None]*11
    estado["suplentes"] = [id_map[i] for i in sup_ids if i in id_map]

    return True

# ══════════════════════════════════════════════════════════
#  ESTADO GLOBAL
# ══════════════════════════════════════════════════════════
JORNADAS_TEMPORADA = 38

OFERTAS_POR_NIVEL = {
    "Regional":    (60, 74),
    "Nacional":    (74, 82),
    "Continental": (82, 88),
    "Mundial":     (88, 99),
}

estado = {
    "liga_actual":     None,
    "equipo1":         None,
    "equipo_editor":   None,
    "jugador_idx":     None,
    "jornada":         0,
    "temporada":       2025,
    "paciencia":       100,
    # SIN energía del manager — ahora la fatiga es de los jugadores
    "nivel_dt":        "Regional",
    "progreso_dt":     0,
    "nombre_dt":       "DT",
    "formacion":       "4-4-2",
    "titulares":       [],
    "suplentes":       [],
    "pos_sel":         None,
    "anim_corriendo":  False,
    "historial":       [],
    "_editor_volver":  "equipo_sel",
}

FORMACIONES = {
    "4-4-2":   ["PO","LATD","DFC","DFC","LATI","MD","MI","MEDO","MEDD","EXD","EXI","DC","DC"],
    "4-3-3":   ["PO","LATD","DFC","DFC","LATI","MI","MEDD","MEDO","EXD","DC","EXI","DC","EXI"],
    "3-5-2":   ["PO","DFC","DFC","DFC","MD","MI","MEDD","MEDO","MI","DC","DC","EXI","EXD"],
    "4-2-3-1": ["PO","LATD","DFC","DFC","LATI","MEDD","MEDD","MEDO","EXD","EXI","MI","DC","DC"],
    "5-3-2":   ["PO","LATD","DFC","DFC","DFC","LATI","MI","MEDD","MI","DC","DC","EXI","EXD"],
}

POSICIONES_TACTICAS = {
    "4-4-2":   [(50,90),(15,68),(38,68),(62,68),(85,68),(15,45),(38,45),(62,45),(85,45),(35,20),(65,20)],
    "4-3-3":   [(50,90),(15,68),(38,68),(62,68),(85,68),(25,45),(50,45),(75,45),(15,18),(50,18),(85,18)],
    "3-5-2":   [(50,90),(20,68),(50,68),(80,68),(10,45),(30,45),(50,45),(70,45),(90,45),(35,18),(65,18)],
    "4-2-3-1": [(50,90),(15,70),(38,70),(62,70),(85,70),(35,55),(65,55),(15,35),(50,35),(85,35),(50,15)],
    "5-3-2":   [(50,90),(10,68),(28,68),(50,68),(72,68),(90,68),(25,45),(50,45),(75,45),(35,18),(65,18)],
}

ETIQUETAS_FORMACION = {
    "4-4-2":   ["PO","LD","DFC","DFC","LI","MD","MC","MC","MI","DC","DC"],
    "4-3-3":   ["PO","LD","DFC","DFC","LI","MC","MC","MC","EXD","DC","EXI"],
    "3-5-2":   ["PO","DFC","DFC","DFC","LD","MC","MC","MC","LI","DC","DC"],
    "4-2-3-1": ["PO","LD","DFC","DFC","LI","MDF","MDF","EXD","MC","EXI","DC"],
    "5-3-2":   ["PO","LD","DFC","DFC","DFC","LI","MC","MC","MC","DC","DC"],
}

# ══════════════════════════════════════════════════════════
#  FATIGA DE JUGADORES
# ══════════════════════════════════════════════════════════
FATIGA_POR_PARTIDO   = 8    # % de fatiga por jugar un partido
RECUPERACION_JORNADA = 5    # % que recuperan los que NO juegan
RECUPERACION_SEMANA  = 12   # % que recupera toda la plantilla al descansar

def media_con_fatiga(jugador):
    """Ajusta la media según la fatiga. Fatiga baja = penalización."""
    fatiga  = jugador.get("fatiga", 100)
    base    = jugador["media"]
    if fatiga >= 80:
        return base
    elif fatiga >= 60:
        return max(1, base - 2)
    elif fatiga >= 40:
        return max(1, base - 5)
    elif fatiga >= 20:
        return max(1, base - 9)
    else:
        return max(1, base - 14)

def aplicar_fatiga_partido(eq):
    """Aplica fatiga a titulares y recupera suplentes/suplentes tras partido."""
    titulares_ids = {j["id"] for j in estado["titulares"] if j and eq is estado["equipo1"]}
    for j in eq.get("jugadores", []):
        if eq is estado["equipo1"] and j["id"] in titulares_ids:
            j["fatiga"] = max(0, j.get("fatiga", 100) - FATIGA_POR_PARTIDO)
        elif eq is estado["equipo1"]:
            # Los que no jugaron recuperan un poco
            j["fatiga"] = min(100, j.get("fatiga", 100) + RECUPERACION_JORNADA)

def aplicar_fatiga_jornada_rival(eq):
    """Fatiga simple para equipos rivales."""
    for j in eq.get("jugadores", []):
        cambio = random.randint(-RECUPERACION_JORNADA, FATIGA_POR_PARTIDO)
        j["fatiga"] = max(0, min(100, j.get("fatiga", 100) - cambio))

def recuperar_fatiga_todos():
    """Al inicio de nueva semana recupera fatiga de toda la liga."""
    eqs = ligas.get(estado["liga_actual"], [])
    for eq in eqs:
        for j in eq.get("jugadores", []):
            j["fatiga"] = min(100, j.get("fatiga", 100) + RECUPERACION_SEMANA)

def color_fatiga(fatiga):
    if fatiga >= 80: return GREEN
    if fatiga >= 60: return YELLOW
    if fatiga >= 40: return GOLD
    return RED

# ══════════════════════════════════════════════════════════
#  LÓGICA DE JUEGO
# ══════════════════════════════════════════════════════════
def recalcular_media_base(eq):
    jug = sorted(eq["jugadores"], key=lambda x: x["media"], reverse=True)
    def pick(pos, cant):
        return [j for j in jug if j["pos"] == pos][:cant]
    once = []
    once += pick("PO",1); once += pick("DFC",2)
    once += pick("LATI",1); once += pick("LATD",1)
    once += pick("MEDD",1); once += pick("MEDO",1)
    once += pick("MI",1); once += pick("MD",1)
    once += pick("EXI",1); once += pick("EXD",1)
    once += pick("DC",1)
    if once:
        eq["media"] = sum(j["media"] for j in once) // len(once)

def once_titular(eq):
    if estado["equipo1"] is eq:
        tit = [j for j in estado["titulares"] if j is not None]
        if tit:
            return tit
    jugadores = sorted(eq["jugadores"], key=lambda x: x["media"], reverse=True)
    if not jugadores:
        return []
    return jugadores[:11]

def bonus_dt_jugador():
    """Bonus del DT del jugador según su nivel."""
    return {"Regional":1,"Nacional":2,"Continental":3,"Mundial":5}.get(estado["nivel_dt"], 0)

def bonus_dt_rival(eq):
    """Bonus del DT rival según su reputación."""
    rep = eq.get("rep_dt", "Regional")
    return {"Regional":1,"Nacional":2,"Continental":3,"Mundial":5}.get(rep, 1)

def media_equipo(eq):
    once = once_titular(eq)
    if not once:
        return eq["media"]
    # Usar media con fatiga
    base = sum(media_con_fatiga(j) for j in once) // max(len(once), 1)
    if eq is estado["equipo1"]:
        base = min(99, base + bonus_dt_jugador())
    else:
        base = min(99, base + bonus_dt_rival(eq))
    return base

def simular_resultado(eq_local, eq_visita):
    m1 = media_equipo(eq_local)
    m2 = media_equipo(eq_visita)
    g1 = sum(1 for _ in range(5) if random.randint(0,100) < m1)
    g2 = sum(1 for _ in range(5) if random.randint(0,100) < m2)
    return g1, g2

def aplicar_resultado(eq_l, eq_v, g1, g2):
    eq_l["pj"]+=1; eq_v["pj"]+=1
    eq_l["gf"]+=g1; eq_l["gc"]+=g2
    eq_v["gf"]+=g2; eq_v["gc"]+=g1
    if g1>g2:    eq_l["puntos"]+=3
    elif g2>g1:  eq_v["puntos"]+=3
    else:        eq_l["puntos"]+=1; eq_v["puntos"]+=1

def subir_reputacion(cant):
    e = estado
    e["progreso_dt"] += cant
    if e["progreso_dt"] >= 100:
        e["progreso_dt"] = 0
        idx = NIVELES_REP.index(e["nivel_dt"])
        if idx < len(NIVELES_REP)-1:
            e["nivel_dt"] = NIVELES_REP[idx+1]
            mostrar_popup_oferta()
    if e["progreso_dt"] < 0:
        e["progreso_dt"] = 0

def nombre_temporada():
    t = estado["temporada"]
    return f"{t}/{str(t+1)[-2:]}"

def resetear_temporada():
    eqs_liga = ligas.get(estado["liga_actual"], [])
    if estado["equipo1"] and eqs_liga:
        clas = sorted(eqs_liga, key=lambda x:(x["puntos"],x["gf"]-x["gc"]), reverse=True)
        pos_final = next((i+1 for i,e in enumerate(clas) if e is estado["equipo1"]), "?")
        estado["historial"].append((nombre_temporada(), estado["equipo1"]["nombre"], pos_final))

    estado["temporada"] += 1
    estado["jornada"]    = 0

    for eq in eqs_liga:
        eq["puntos"]=0; eq["pj"]=0; eq["gf"]=0; eq["gc"]=0

    for eq in eqs_liga:
        for j in eq["jugadores"]:
            if j["edad"] < 28 and j["media"] < j["potencial"]:
                j["media"] = min(j["potencial"], j["media"] + random.randint(0,2))
            elif j["edad"] > 32:
                j["media"] = max(55, j["media"] - random.randint(0,2))
            j["edad"]   += 1
            j["fatiga"]  = 100   # descanso de pretemporada
        recalcular_media_base(eq)

    estado["titulares"] = [None]*11
    estado["suplentes"] = []
    guardar_bd_base()

# ══════════════════════════════════════════════════════════
#  LÓGICA TÁCTICAS DEL EDITOR (cualquier equipo)
# ══════════════════════════════════════════════════════════
# Estas variables guardan el estado de la pantalla tacticas_editor
_tac_ed = {
    "eq":          None,   # equipo que se está editando
    "titulares":   [],     # lista de 11 (puede tener None)
    "suplentes":   [],     # hasta 9
    "formacion":   "4-4-2",
    "pos_sel":     None,
    "modo_lista":  "disponibles",  # "disponibles" | "suplentes" | "reserva"
}

def _tac_ed_get_reserva():
    """Jugadores que no son ni titulares ni suplentes."""
    eq = _tac_ed["eq"]
    if not eq: return []
    todos = eq.get("jugadores", [])
    usados = set(id(j) for j in _tac_ed["titulares"] if j)
    usados |= set(id(j) for j in _tac_ed["suplentes"])
    return [j for j in todos if id(j) not in usados]

def _tac_ed_get_disponibles():
    """Jugadores que no están en la cancha (suplentes + reserva)."""
    eq = _tac_ed["eq"]
    if not eq: return []
    todos = eq.get("jugadores", [])
    en_cancha = set(id(j) for j in _tac_ed["titulares"] if j)
    return [j for j in todos if id(j) not in en_cancha]

def guardar_tacticas_en_equipo():
    """Persiste titulares/suplentes dentro del propio dict del equipo."""
    eq = _tac_ed["eq"]
    if not eq: return
    eq["tac_titulares_ids"] = [j["id"] if j else None for j in _tac_ed["titulares"]]
    eq["tac_suplentes_ids"] = [j["id"] for j in _tac_ed["suplentes"]]
    eq["tac_formacion"]     = _tac_ed["formacion"]
    guardar_bd_base()

def cargar_tacticas_desde_equipo(eq):
    """Restaura titulares/suplentes del equipo al abrir el editor."""
    _tac_ed["eq"]       = eq
    _tac_ed["formacion"] = eq.get("tac_formacion", "4-4-2")
    id_map = {j["id"]: j for j in eq.get("jugadores", []) if "id" in j}
    tit_ids = eq.get("tac_titulares_ids", [None]*11)
    sup_ids = eq.get("tac_suplentes_ids", [])
    _tac_ed["titulares"] = [id_map.get(i) if i else None for i in tit_ids]
    if len(_tac_ed["titulares"]) != 11:
        _tac_ed["titulares"] = [None]*11
    _tac_ed["suplentes"] = [id_map[i] for i in sup_ids if i in id_map]
    _tac_ed["pos_sel"]   = None

def generar_ofertas():
    nivel = estado["nivel_dt"]
    m_min, m_max = OFERTAS_POR_NIVEL[nivel]
    candidatos = []
    for nliga, eqs in ligas.items():
        for eq in eqs:
            if eq is not estado["equipo1"] and m_min <= eq["media"] <= m_max:
                candidatos.append((nliga, eq))
    if not candidatos:
        for nliga, eqs in ligas.items():
            for eq in eqs:
                if eq is not estado["equipo1"]:
                    candidatos.append((nliga, eq))
    random.shuffle(candidatos)
    return candidatos[:3]

def mostrar_popup_oferta():
    nivel  = estado["nivel_dt"]
    ofertas = generar_ofertas()
    if not ofertas:
        return
    nombres = ", ".join(e["nombre"] for _, e in ofertas[:2])
    messagebox.showinfo("Nueva reputacion: "+nivel,
        "Subiste a nivel "+nivel+"!\n\nEquipos interesados:\n"+nombres+" y otros.")

# ══════════════════════════════════════════════════════════
#  VENTANA PRINCIPAL
# ══════════════════════════════════════════════════════════
root = tk.Tk()
root.title("⚽ Football Manager")
root.geometry("980x740")
root.configure(bg=DARK)
root.resizable(True, True)

SCREENS = ["inicio","continente_sel","liga_sel","equipo_sel","juego","editor_lista",
           "editor_equipo","plantilla","tacticas","tabla_liga","crear_liga",
           "tacticas_editor"]
frames = {}
for sc in SCREENS:
    f = tk.Frame(root, bg=DARK)
    f.grid(row=0, column=0, sticky="nsew")
    frames[sc] = f
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

def show(sc):
    frames[sc].tkraise()

def btn(parent, text, cmd, color=ACCENT, fg=WHITE, font=FM, **kw):
    return tk.Button(parent, text=text, command=cmd, bg=color, fg=fg, font=font,
                     relief="flat", padx=10, pady=5,
                     activebackground=GREEN, activeforeground=DARK,
                     cursor="hand2", **kw)

def lbl(parent, text, font=FM, fg=WHITE, **kw):
    return tk.Label(parent, text=text, font=font, fg=fg, bg=DARK, **kw)

def entry_dark(parent, width=20):
    return tk.Entry(parent, width=width, font=FM, bg=PANEL, fg=WHITE,
                    insertbackground=WHITE, relief="flat", bd=4)

# ══════════════════════════════════════════════════════════
#  PANTALLA INICIO
# ══════════════════════════════════════════════════════════
fi = frames["inicio"]
tk.Label(fi, text="⚽  FOOTBALL  MANAGER", font=("Consolas",24,"bold"),
         fg=GREEN, bg=DARK).pack(pady=(50,6))
tk.Label(fi, text="Construí tu legado", font=FM, fg=GRAY, bg=DARK).pack()
tk.Frame(fi, bg=PANEL2, height=1, width=300).pack(pady=20)

fi_form = tk.Frame(fi, bg=DARK)
fi_form.pack(pady=4)
tk.Label(fi_form, text="Tu nombre:", font=FM, fg=WHITE, bg=DARK).grid(row=0, column=0, padx=8)
entry_dt_nombre = entry_dark(fi_form, 22)
entry_dt_nombre.grid(row=0, column=1)
entry_dt_nombre.insert(0, "DT")

tk.Label(fi, text="Reputación: siempre comienza en  Regional",
         font=FS, fg=GRAY, bg=DARK).pack(pady=4)

tk.Frame(fi, bg=PANEL2, height=1, width=400).pack(pady=12)

fi_botones = tk.Frame(fi, bg=DARK)
fi_botones.pack(pady=6)

def nueva_partida():
    if os.path.exists(SAVE_FILE):
        if not messagebox.askyesno("Nueva Partida",
                "¿Seguro querés empezar una nueva partida?\nSe perderá la partida guardada."):
            return
        os.remove(SAVE_FILE)
    estado["nombre_dt"]   = entry_dt_nombre.get().strip() or "DT"
    estado["nivel_dt"]    = "Regional"   # SIEMPRE empieza en Regional
    estado["progreso_dt"] = 0
    estado["jornada"]     = 0
    estado["temporada"]   = 2025
    estado["paciencia"]   = 100
    estado["historial"]   = []
    estado["liga_actual"] = None
    estado["equipo1"]     = None
    estado["titulares"]   = [None]*11
    estado["suplentes"]   = []
    for eqs in ligas.values():
        for eq in eqs:
            eq["puntos"]=0; eq["pj"]=0; eq["gf"]=0; eq["gc"]=0
    cargar_lista_continentes()
    show("continente_sel")

def continuar_partida():
    if not hay_partida_guardada():
        messagebox.showinfo("Sin guardado","No hay ninguna partida guardada.")
        return
    if cargar_partida_guardada():
        actualizar_ui_juego()
        show("juego")
    else:
        messagebox.showerror("Error","No se pudo cargar la partida guardada.")

lbl_continuar = tk.Label(fi_botones, text="", font=FS, fg=GRAY, bg=DARK)
lbl_continuar.grid(row=1, column=0, columnspan=2, pady=4)

def actualizar_boton_continuar():
    if hay_partida_guardada():
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            info = (f"Partida guardada: {data.get('nombre_dt','DT')} "
                    f"— {data.get('equipo1_nombre','?')} "
                    f"({data.get('liga_actual','?')}) "
                    f"T{data.get('temporada','?')} J{data.get('jornada','?')}")
            lbl_continuar.config(text=info, fg=GOLD)
            btn_continuar.config(state="normal", bg=ACCENT)
        except Exception:
            lbl_continuar.config(text="Partida guardada encontrada", fg=GOLD)
            btn_continuar.config(state="normal", bg=ACCENT)
    else:
        lbl_continuar.config(text="No hay partida guardada", fg=GRAY)
        btn_continuar.config(state="disabled", bg=PANEL2)

btn_nueva     = btn(fi_botones, "▶  NUEVA PARTIDA",     nueva_partida,     color=GREEN, fg=DARK)
btn_nueva.grid(row=0, column=0, padx=12, pady=6, ipadx=10)
btn_continuar = btn(fi_botones, "⏩  CONTINUAR PARTIDA", continuar_partida, color=ACCENT)
btn_continuar.grid(row=0, column=1, padx=12, pady=6, ipadx=10)

def mostrar_inicio():
    actualizar_boton_continuar()
    show("inicio")

# ══════════════════════════════════════════════════════════
#  SELECCIÓN DE CONTINENTE
# ══════════════════════════════════════════════════════════
fco = frames["continente_sel"]
tk.Label(fco, text="🌍 Elegí un Continente", font=FT, fg=GOLD, bg=DARK).pack(pady=(30,10))

frame_co_wrap = tk.Frame(fco, bg=DARK)
frame_co_wrap.pack(fill="both", expand=True, padx=60)

lista_continentes = tk.Listbox(frame_co_wrap, bg=PANEL, fg=WHITE, font=FM,
                                selectbackground=ACCENT, relief="flat",
                                borderwidth=0, highlightthickness=0, height=12)
lista_continentes.pack(fill="both", expand=True)

def cargar_lista_continentes():
    lista_continentes.delete(0, tk.END)
    for cont in continentes:
        n_ligas = len(continentes[cont])
        lista_continentes.insert(tk.END, f"  {cont}  ({n_ligas} liga{'s' if n_ligas!=1 else ''})")

def elegir_continente():
    if not lista_continentes.curselection():
        return
    cont_nombre = list(continentes.keys())[lista_continentes.curselection()[0]]
    estado["_continente_actual"] = cont_nombre
    cargar_lista_ligas(cont_nombre)
    show("liga_sel")

fco_btn = tk.Frame(fco, bg=DARK)
fco_btn.pack(pady=10)
btn(fco_btn, "✔ Elegir Continente", elegir_continente, color=GREEN, fg=DARK).pack(side="left", padx=8)
btn(fco_btn, "◀ Inicio",            mostrar_inicio,    color=PANEL2).pack(side="left", padx=8)

# ══════════════════════════════════════════════════════════
#  SELECCIÓN DE LIGA
# ══════════════════════════════════════════════════════════
fls = frames["liga_sel"]
lbl_liga_titulo = tk.Label(fls, text="Elegí una Liga", font=FT, fg=GOLD, bg=DARK)
lbl_liga_titulo.pack(pady=(30,10))

frame_ligas_wrap = tk.Frame(fls, bg=DARK)
frame_ligas_wrap.pack(fill="both", expand=True, padx=30)
sc_ligas = tk.Scrollbar(frame_ligas_wrap)
sc_ligas.pack(side="right", fill="y")
lista_ligas_lb = tk.Listbox(frame_ligas_wrap, yscrollcommand=sc_ligas.set,
                             bg=PANEL, fg=WHITE, font=FM, selectbackground=ACCENT,
                             relief="flat", borderwidth=0, highlightthickness=0, height=14)
lista_ligas_lb.pack(fill="both", expand=True)
sc_ligas.config(command=lista_ligas_lb.yview)

def cargar_lista_ligas(cont=None):
    lista_ligas_lb.delete(0, tk.END)
    cont = cont or estado.get("_continente_actual")
    ligas_del_cont = continentes.get(cont, list(ligas.keys()))
    lbl_liga_titulo.config(text=f"Ligas — {cont}" if cont else "Elegí una Liga")
    estado["_ligas_visibles"] = ligas_del_cont
    for nliga in ligas_del_cont:
        eqs = ligas.get(nliga, [])
        lista_ligas_lb.insert(tk.END, f"  {nliga}  ({len(eqs)} equipos)")

def elegir_liga():
    if not lista_ligas_lb.curselection():
        return
    ligas_visibles = estado.get("_ligas_visibles", list(ligas.keys()))
    nombre_liga = ligas_visibles[lista_ligas_lb.curselection()[0]]
    estado["liga_actual"] = nombre_liga
    cargar_lista_equipos()
    show("equipo_sel")

fbls = tk.Frame(fls, bg=DARK)
fbls.pack(pady=10)
btn(fbls, "✔ Elegir Liga",    elegir_liga,              color=GREEN, fg=DARK).pack(side="left", padx=8)
btn(fbls, "➕ Crear Liga",     lambda: show("crear_liga"), color=YELLOW, fg=DARK).pack(side="left", padx=8)
btn(fbls, "◀ Continentes",    lambda: show("continente_sel"), color=PANEL2).pack(side="left", padx=8)

# ══════════════════════════════════════════════════════════
#  CREAR LIGA
# ══════════════════════════════════════════════════════════
fcl = frames["crear_liga"]
tk.Label(fcl, text="➕ CREAR LIGA", font=FT, fg=GREEN, bg=DARK).pack(pady=(25,10))

fclf = tk.Frame(fcl, bg=DARK)
fclf.pack(pady=8)
tk.Label(fclf, text="Nombre de la liga:", font=FM, fg=WHITE, bg=DARK).grid(row=0,column=0,padx=6)
entry_nombre_liga = entry_dark(fclf, 24)
entry_nombre_liga.grid(row=0,column=1)

tk.Label(fclf, text="Continente:", font=FM, fg=WHITE, bg=DARK).grid(row=1,column=0,padx=6,pady=6)
cont_var = tk.StringVar(value=list(continentes.keys())[0] if continentes else "Europa 🌍")
cont_menu = tk.OptionMenu(fclf, cont_var, *list(continentes.keys()))
cont_menu.config(bg=PANEL, fg=WHITE, font=FM, relief="flat",
                 highlightthickness=0, activebackground=ACCENT)
cont_menu["menu"].config(bg=PANEL, fg=WHITE, font=FM)
cont_menu.grid(row=1,column=1,sticky="w",padx=6)

tk.Label(fcl, text="Equipos (nombre, media — uno por línea):",
         font=FS, fg=GRAY, bg=DARK).pack(pady=(12,2))
tk.Label(fcl, text='  Ej: "Real Madrid, 94"', font=FS, fg=GRAY, bg=DARK).pack()

text_equipos_liga = tk.Text(fcl, height=10, width=48, font=FS,
                             bg=PANEL, fg=WHITE, insertbackground=WHITE,
                             relief="flat", bd=4)
text_equipos_liga.pack(padx=20, pady=8)

def crear_liga_nueva():
    nombre = entry_nombre_liga.get().strip()
    if not nombre:
        messagebox.showerror("Error","Poné un nombre para la liga.")
        return
    cont = cont_var.get()
    lineas = text_equipos_liga.get("1.0", tk.END).strip().split("\n")
    nuevos_equipos = []
    for linea in lineas:
        linea = linea.strip()
        if not linea: continue
        partes = linea.split(",")
        if len(partes) < 2:
            messagebox.showerror("Error", f"Línea mal formateada: '{linea}'"); return
        try:
            media = int(partes[1].strip())
        except ValueError:
            messagebox.showerror("Error", f"Media inválida en: '{linea}'"); return
        nuevos_equipos.append((partes[0].strip(), media))
    if len(nuevos_equipos) < 2:
        messagebox.showerror("Error","Necesitás al menos 2 equipos."); return
    ligas[nombre] = [crear_equipo_vacio(n, m) for n, m in nuevos_equipos]
    if cont not in continentes:
        continentes[cont] = []
    if nombre not in continentes[cont]:
        continentes[cont].append(nombre)
    guardar_bd_base()
    messagebox.showinfo("Liga creada", f"'{nombre}' creada con {len(nuevos_equipos)} equipos.")
    cargar_lista_continentes()
    show("continente_sel")

fcl_btn = tk.Frame(fcl, bg=DARK)
fcl_btn.pack(pady=10)
btn(fcl_btn, "✔ Crear Liga", crear_liga_nueva,              color=GREEN, fg=DARK).pack(side="left", padx=8)
btn(fcl_btn, "◀ Cancelar",   lambda: show("liga_sel"),       color=ACCENT).pack(side="left", padx=8)

# ══════════════════════════════════════════════════════════
#  SELECCIÓN DE EQUIPO
# ══════════════════════════════════════════════════════════
feq = frames["equipo_sel"]
tk.Label(feq, text="Elegí tu Equipo", font=FT, fg=GOLD, bg=DARK).pack(pady=(25,8))

frame_eq_wrap = tk.Frame(feq, bg=DARK)
frame_eq_wrap.pack(fill="both", expand=True, padx=30)
sc_eq = tk.Scrollbar(frame_eq_wrap)
sc_eq.pack(side="right", fill="y")
lista_equipos = tk.Listbox(frame_eq_wrap, yscrollcommand=sc_eq.set,
                           bg=PANEL, fg=WHITE, font=FM, selectbackground=ACCENT,
                           relief="flat", borderwidth=0, highlightthickness=0, height=14)
lista_equipos.pack(fill="both", expand=True)
sc_eq.config(command=lista_equipos.yview)

def cargar_lista_equipos():
    lista_equipos.delete(0, tk.END)
    eqs = ligas.get(estado["liga_actual"], [])
    for e in eqs:
        recalcular_media_base(e)
        dt_info = f" | DT: {e.get('dt','?')[:14]} ({e.get('rep_dt','?')})"
        lista_equipos.insert(tk.END, f"  {e['nombre']}  (Media: {e['media']}){dt_info}")

def confirmar_equipo():
    if not lista_equipos.curselection():
        return
    eqs = ligas[estado["liga_actual"]]
    estado["equipo1"] = eqs[lista_equipos.curselection()[0]]
    estado["titulares"] = [None]*11
    estado["suplentes"] = []
    actualizar_ui_juego()
    show("juego")

def abrir_editor_lista(volver_a=None):
    liga = estado["liga_actual"]
    lista_ed.delete(0, tk.END)
    for e in ligas.get(liga, []):
        lista_ed.insert(tk.END, f"  {e['nombre']}  (Media: {e['media']})")
    estado["_editor_volver"] = volver_a or "equipo_sel"
    show("editor_lista")

feq_btn = tk.Frame(feq, bg=DARK)
feq_btn.pack(pady=10)
btn(feq_btn, "✔ Elegir Equipo",     confirmar_equipo,                       color=GREEN, fg=DARK).pack(side="left", padx=8)
btn(feq_btn, "✏ Editor de Equipos", lambda: abrir_editor_lista("equipo_sel"), color=ACCENT).pack(side="left", padx=8)
btn(feq_btn, "◀ Cambiar Liga",      lambda: show("liga_sel"),                 color=PANEL2).pack(side="left", padx=8)

# ══════════════════════════════════════════════════════════
#  JUEGO
# ══════════════════════════════════════════════════════════
fj = frames["juego"]

top = tk.Frame(fj, bg=PANEL, pady=6)
top.pack(fill="x")
lbl_dt_top  = tk.Label(top, text="DT", font=FM, fg=GRAY, bg=PANEL)
lbl_dt_top.pack(side="left", padx=14)
lbl_rep_top = tk.Label(top, text="Regional 0%", font=FM, fg=YELLOW, bg=PANEL)
lbl_rep_top.pack(side="left", padx=14)
lbl_pac_top = tk.Label(top, text="Paciencia: 100%", font=FM, fg=GREEN, bg=PANEL)
lbl_pac_top.pack(side="right", padx=14)

cj = tk.Frame(fj, bg=DARK)
cj.pack(fill="both", expand=True)

lp = tk.Frame(cj, bg=DARK, width=270)
lp.pack(side="left", fill="y", padx=8, pady=8)
lp.pack_propagate(False)
tk.Label(lp, text="ONCE TITULAR", font=("Consolas",11,"bold"), fg=YELLOW, bg=DARK).pack(pady=(8,4))

frm_once = tk.Frame(lp, bg=DARK)
frm_once.pack(fill="both", expand=True)
sc_once = tk.Scrollbar(frm_once)
sc_once.pack(side="right", fill="y")
lb_once = tk.Listbox(frm_once, yscrollcommand=sc_once.set, bg=PANEL, fg=WHITE,
                     font=FS, relief="flat", borderwidth=0, highlightthickness=0,
                     selectbackground=ACCENT, height=14)
lb_once.pack(fill="both", expand=True)
sc_once.config(command=lb_once.yview)

rp = tk.Frame(cj, bg=DARK)
rp.pack(side="left", fill="both", expand=True, padx=8, pady=8)

tk.Label(rp, text="PARTIDO", font=("Consolas",13,"bold"), fg=YELLOW, bg=DARK).pack(pady=(10,0))
lbl_partido   = tk.Label(rp, text="—  vs  —", font=FM, fg=GRAY, bg=DARK)
lbl_partido.pack()
lbl_resultado = tk.Label(rp, text="- : -", font=FB, fg=WHITE, bg=DARK)
lbl_resultado.pack(pady=6)

lbl_jornada_resultados = tk.Label(rp, text="", font=FS, fg=GRAY, bg=DARK, justify="left")
lbl_jornada_resultados.pack(pady=2)

bp_f = tk.Frame(rp, bg=DARK)
bp_f.pack(pady=2)
tk.Label(bp_f, text="PACIENCIA:", font=FS, fg=GRAY, bg=DARK).pack(side="left")
canvas_pac = tk.Canvas(bp_f, width=180, height=12, bg=PANEL, highlightthickness=0)
canvas_pac.pack(side="left", padx=6)

lbl_minuto = tk.Label(rp, text="", font=("Consolas",13,"bold"), fg=GRAY, bg=DARK)
lbl_minuto.pack()
lbl_puntos  = tk.Label(rp, text="", font=FM, fg=WHITE, bg=DARK)
lbl_puntos.pack(pady=4)

fbj = tk.Frame(rp, bg=DARK)
fbj.pack(pady=12)

# ── despido ─────────────────────────────────────────────
def mostrar_despido():
    estado["paciencia"] = 0
    estado["anim_corriendo"] = False
    ofertas = generar_ofertas()
    if not ofertas:
        messagebox.showinfo("Despedido","No hay ofertas. Fin del juego.")
        return
    win = tk.Toplevel(root)
    win.title("Despedido")
    win.configure(bg=DARK)
    win.geometry("520x440")
    win.grab_set()
    tk.Label(win, text="DESPEDIDO", font=("Consolas",20,"bold"), fg=RED, bg=DARK).pack(pady=(20,4))
    tk.Label(win, text=f"La paciencia de {estado['equipo1']['nombre']} se agotó.",
             font=FM, fg=GRAY, bg=DARK).pack()
    tk.Label(win, text="Nuevas oportunidades:", font=FM, fg=WHITE, bg=DARK).pack(pady=(14,4))
    for liga_nombre, eq in ofertas:
        fof = tk.Frame(win, bg=PANEL, pady=8, padx=12)
        fof.pack(fill="x", padx=20, pady=4)
        tk.Label(fof, text=eq["nombre"], font=("Consolas",12,"bold"), fg=GOLD, bg=PANEL).grid(row=0,column=0,sticky="w")
        tk.Label(fof, text=liga_nombre, font=FS, fg=GRAY, bg=PANEL).grid(row=1,column=0,sticky="w")
        tk.Label(fof, text=f"Media:{eq['media']}  DT:{eq.get('dt','?')[:12]} ({eq.get('rep_dt','?')})",
                 font=FS, fg=WHITE, bg=PANEL).grid(row=0,column=1,padx=12)
        def aceptar(l=liga_nombre, e=eq, w=win):
            w.destroy()
            estado["liga_actual"]=l; estado["equipo1"]=e
            estado["paciencia"]=100
            estado["titulares"]=[None]*11; estado["suplentes"]=[]
            lbl_partido.config(text=f"Nuevo trabajo: {e['nombre']} en {l}")
            lbl_resultado.config(text="- : -", fg=WHITE)
            lbl_minuto.config(text="")
            lbl_jornada_resultados.config(text="")
            actualizar_ui_juego()
            guardar_partida_actual()
            show("juego")
        tk.Button(fof, text="Aceptar oferta", command=aceptar,
                  bg=GREEN, fg=DARK, font=FS, relief="flat", padx=8, pady=3,
                  cursor="hand2").grid(row=0,column=2,rowspan=2,padx=8)
    def rechazar(w=win):
        w.destroy()
        messagebox.showinfo("Retirado","Decidiste retirarte. Fin del juego.")
    tk.Button(win, text="Retirarme del fútbol", command=rechazar,
              bg=PANEL2, fg=GRAY, font=FS, relief="flat", padx=10, pady=5,
              cursor="hand2").pack(pady=16)

def verificar_fin_temporada():
    if estado["jornada"] >= JORNADAS_TEMPORADA:
        mostrar_fin_temporada()

def mostrar_fin_temporada():
    eqs  = ligas.get(estado["liga_actual"], [])
    camp = max(eqs, key=lambda x:(x["puntos"],x["gf"]-x["gc"])) if eqs else None
    temp = nombre_temporada()
    prox = f"{estado['temporada']+1}/{str(estado['temporada']+2)[-2:]}"
    msg  = (f"FIN DE TEMPORADA {temp}\n\n"
            + (f"CAMPEÓN: {camp['nombre']}\nPts:{camp['puntos']} GF:{camp['gf']} GC:{camp['gc']}\n\n" if camp else "")
            + f"¿Iniciar temporada {prox}?")
    if messagebox.askyesno("Fin de temporada", msg):
        resetear_temporada()
        lbl_partido.config(text=f"Temporada {nombre_temporada()} — Jornada 1")
        lbl_minuto.config(text="")
        lbl_resultado.config(text="- : -", fg=WHITE)
        lbl_jornada_resultados.config(text="")
        actualizar_ui_juego()
        guardar_partida_actual()

# ── JUGAR PARTIDO animado ────────────────────────────────
def simular_partido_ui():
    if estado["anim_corriendo"]:
        return
    eq1  = estado["equipo1"]
    liga = estado["liga_actual"]
    if not eq1 or not liga:
        messagebox.showerror("Error","Primero elegí una liga y un equipo.")
        return
    if estado["jornada"] >= JORNADAS_TEMPORADA:
        mostrar_fin_temporada()
        return

    eqs     = ligas[liga]
    rivales = [e for e in eqs if e is not eq1]
    if not rivales:
        return
    rival = random.choice(rivales)

    # Simular resto de jornada
    otros_equipos = [e for e in eqs if e is not eq1 and e is not rival]
    random.shuffle(otros_equipos)
    otros_resultados = []
    for i in range(0, len(otros_equipos)-1, 2):
        l, v = otros_equipos[i], otros_equipos[i+1]
        g1, g2 = simular_resultado(l, v)
        aplicar_resultado(l, v, g1, g2)
        aplicar_fatiga_jornada_rival(l)
        aplicar_fatiga_jornada_rival(v)
        otros_resultados.append(f"{l['nombre'][:10]} {g1}-{g2} {v['nombre'][:10]}")

    lbl_jornada_resultados.config(text="\n".join(otros_resultados[:8]), fg=GRAY)

    g1_final, g2_final = simular_resultado(eq1, rival)

    eventos = []
    for _ in range(g1_final): eventos.append((random.randint(1,90), "local"))
    for _ in range(g2_final): eventos.append((random.randint(1,90), "visita"))
    eventos.sort(key=lambda x: x[0])

    minuto_sim = [0]
    g_local    = [0]
    g_visita   = [0]
    ev_idx     = [0]
    estado["anim_corriendo"] = True

    lbl_partido.config(text=f"J{estado['jornada']+1}: {eq1['nombre']} vs {rival['nombre']}", fg=WHITE)
    lbl_resultado.config(text="0  :  0", fg=WHITE)
    lbl_minuto.config(text="'0")

    def tick():
        if minuto_sim[0] > 90:
            estado["anim_corriendo"] = False
            estado["jornada"] += 1
            aplicar_resultado(eq1, rival, g_local[0], g_visita[0])
            aplicar_fatiga_partido(eq1)
            aplicar_fatiga_jornada_rival(rival)
            recuperar_fatiga_todos()

            if g_local[0] > g_visita[0]:
                subir_reputacion(5)
                lbl_resultado.config(fg=GREEN)
            elif g_local[0] < g_visita[0]:
                estado["paciencia"] -= 10
                subir_reputacion(-3)
                lbl_resultado.config(fg=RED)
            else:
                lbl_resultado.config(fg=YELLOW)

            lbl_minuto.config(text="FT")
            actualizar_ui_juego()
            guardar_partida_actual()
            guardar_bd_base()
            if estado["paciencia"] <= 0:
                mostrar_despido(); return
            verificar_fin_temporada()
            return

        while ev_idx[0] < len(eventos) and eventos[ev_idx[0]][0] <= minuto_sim[0]:
            _, lado = eventos[ev_idx[0]]
            if lado == "local":
                g_local[0] += 1
                lbl_resultado.config(fg=GREEN)
            else:
                g_visita[0] += 1
                lbl_resultado.config(fg=RED)
            lbl_resultado.config(text=f"{g_local[0]}  :  {g_visita[0]}")
            ev_idx[0] += 1

        lbl_minuto.config(text=f"'{minuto_sim[0]}")
        minuto_sim[0] += 1
        root.after(28, tick)

    tick()

# ── Jornada completa (sin animación) ───────────────────
def sim_jornada():
    if estado["anim_corriendo"]: return
    if estado["jornada"] >= JORNADAS_TEMPORADA:
        mostrar_fin_temporada(); return
    eqs = ligas[estado["liga_actual"]]
    eq1 = estado["equipo1"]
    lista_j = eqs[:]
    random.shuffle(lista_j)
    estado["jornada"] += 1
    resultados = []
    for i in range(0, len(lista_j)-1, 2):
        l, v = lista_j[i], lista_j[i+1]
        g1, g2 = simular_resultado(l, v)
        aplicar_resultado(l, v, g1, g2)
        aplicar_fatiga_jornada_rival(l)
        aplicar_fatiga_jornada_rival(v)
        resultados.append(f"{l['nombre'][:10]} {g1}-{g2} {v['nombre'][:10]}")
        if l is eq1 or v is eq1:
            aplicar_fatiga_partido(eq1)
            if (l is eq1 and g1>g2) or (v is eq1 and g2>g1):
                subir_reputacion(5)
            elif (l is eq1 and g1<g2) or (v is eq1 and g2<g1):
                estado["paciencia"]-=10; subir_reputacion(-3)
    recuperar_fatiga_todos()
    lbl_partido.config(text=f"Jornada {estado['jornada']} — {nombre_temporada()}")
    lbl_minuto.config(text="")
    lbl_resultado.config(text="✓", fg=GREEN)
    lbl_jornada_resultados.config(text="\n".join(resultados[:10]), fg=GRAY)
    actualizar_ui_juego()
    guardar_partida_actual()
    guardar_bd_base()
    if estado["paciencia"] <= 0:
        mostrar_despido(); return
    verificar_fin_temporada()

# ── Temporada completa ────────────────────────────────
def sim_temporada():
    if estado["anim_corriendo"]: return
    restantes = JORNADAS_TEMPORADA - estado["jornada"]
    if restantes <= 0:
        mostrar_fin_temporada(); return
    for _ in range(restantes):
        if estado["jornada"] >= JORNADAS_TEMPORADA: break
        eqs  = ligas[estado["liga_actual"]]
        eq1  = estado["equipo1"]
        lista_j = eqs[:]
        random.shuffle(lista_j)
        estado["jornada"] += 1
        for i in range(0, len(lista_j)-1, 2):
            l, v = lista_j[i], lista_j[i+1]
            g1, g2 = simular_resultado(l, v)
            aplicar_resultado(l, v, g1, g2)
            aplicar_fatiga_jornada_rival(l)
            aplicar_fatiga_jornada_rival(v)
            if l is eq1 or v is eq1:
                aplicar_fatiga_partido(eq1)
                if (l is eq1 and g1>g2) or (v is eq1 and g2>g1):
                    subir_reputacion(5)
                elif (l is eq1 and g1<g2) or (v is eq1 and g2<g1):
                    estado["paciencia"]-=10; subir_reputacion(-3)
        recuperar_fatiga_todos()
    lbl_partido.config(text=f"Temporada {nombre_temporada()} finalizada")
    lbl_minuto.config(text="")
    lbl_resultado.config(text="FT", fg=GOLD)
    lbl_jornada_resultados.config(text="")
    actualizar_ui_juego()
    guardar_partida_actual()
    mostrar_fin_temporada()

btn(fbj,"⚽ JUGAR PARTIDO", simular_partido_ui, color=GREEN,    fg=DARK).grid(row=0,column=0,padx=5,pady=3)
btn(fbj,"📅 JORNADA LIGA",  sim_jornada,        color=ACCENT).grid(row=0,column=1,padx=5,pady=3)
btn(fbj,"⏩ TEMPORADA",     sim_temporada,       color="#6f42c1").grid(row=1,column=0,padx=5,pady=3)
btn(fbj,"📊 TABLA",         lambda:[actualizar_tabla(),show("tabla_liga")], color=ACCENT).grid(row=1,column=1,padx=5,pady=3)
btn(fbj,"🎯 TÁCTICAS",      lambda:abrir_tacticas(),    color=YELLOW,fg=DARK).grid(row=2,column=0,padx=5,pady=3)
btn(fbj,"✏ EDITOR",        lambda:abrir_editor_lista("juego"), color=PANEL2).grid(row=2,column=1,padx=5,pady=3)
btn(fbj,"💾 GUARDAR",       guardar_partida_actual,      color=PANEL2).grid(row=3,column=0,columnspan=2,padx=5,pady=3)

def actualizar_ui_juego():
    e   = estado
    eq1 = e["equipo1"]
    media_real = media_equipo(eq1) if eq1 else "—"
    lbl_dt_top.config(text=(f"DT: {e['nombre_dt']}  •  "
                            f"{eq1['nombre'] if eq1 else ''}  "
                            f"[{nombre_temporada()}  J{e['jornada']}/{JORNADAS_TEMPORADA}]  "
                            f"Media:{media_real}"))
    color_rep = [GREEN,YELLOW,GOLD,"#58a6ff"][NIVELES_REP.index(e["nivel_dt"])]
    lbl_rep_top.config(text=f"{e['nivel_dt']}  {e['progreso_dt']}%  +{bonus_dt_jugador()}", fg=color_rep)
    col_pac = GREEN if e["paciencia"]>=70 else YELLOW if e["paciencia"]>=40 else RED
    lbl_pac_top.config(text=f"Pac:{e['paciencia']}%", fg=col_pac)
    canvas_pac.delete("all")
    canvas_pac.create_rectangle(0,0,max(0,e["paciencia"]*1.8),12,fill=col_pac,outline="")
    if eq1:
        lbl_puntos.config(text=f"PJ:{eq1['pj']}  Pts:{eq1['puntos']}  GF:{eq1['gf']}  GC:{eq1['gc']}  DG:{eq1['gf']-eq1['gc']}")
        lb_once.delete(0,tk.END)
        for j in once_titular(eq1):
            fat   = j.get("fatiga", 100)
            mfat  = media_con_fatiga(j)
            ico   = "🟢" if fat>=80 else "🟡" if fat>=60 else "🟠" if fat>=40 else "🔴"
            lb_once.insert(tk.END, f" {j['pos']:5} {j['nombre'][:14]:14} {mfat} {ico}{fat}%")

# ══════════════════════════════════════════════════════════
#  TABLA DE LIGA
# ══════════════════════════════════════════════════════════
ftl = frames["tabla_liga"]
tk.Label(ftl, text="🏆 TABLA", font=FT, fg=GOLD, bg=DARK).pack(pady=(14,6))

cols_t = ("Pos","Equipo","DT","Rep.DT","PJ","Pts","GF","GC","DG")
style  = ttk.Style()
style.theme_use("default")
style.configure("T.Treeview", background=PANEL, foreground=WHITE,
                fieldbackground=PANEL, rowheight=22, font=FS)
style.configure("T.Treeview.Heading", background=ACCENT, foreground=WHITE,
                font=("Consolas",10,"bold"))
style.map("T.Treeview", background=[("selected",ACCENT)])

tabla_tv = ttk.Treeview(ftl, columns=cols_t, show="headings", height=22, style="T.Treeview")
anchos = {"Pos":40,"Equipo":160,"DT":130,"Rep.DT":80,"PJ":45,"Pts":45,"GF":45,"GC":45,"DG":45}
for c in cols_t:
    tabla_tv.heading(c, text=c)
    tabla_tv.column(c, width=anchos[c], anchor="center")
tabla_tv.pack(fill="both", expand=True, padx=15)
btn(ftl, "◀ Volver", lambda: show("juego"), color=ACCENT).pack(pady=8)

def actualizar_tabla():
    tabla_tv.delete(*tabla_tv.get_children())
    eqs  = ligas.get(estado["liga_actual"], [])
    clas = sorted(eqs, key=lambda x:(x["puntos"],x["gf"]-x["gc"]), reverse=True)
    for i, eq in enumerate(clas):
        dg  = eq["gf"]-eq["gc"]
        tag = "mi" if eq==estado["equipo1"] else ("top" if i<3 else "normal")
        tabla_tv.insert("","end",
            values=(i+1, eq["nombre"], eq.get("dt","?")[:14],
                    eq.get("rep_dt","?"), eq["pj"], eq["puntos"],
                    eq["gf"], eq["gc"], dg),
            tags=(tag,))
    tabla_tv.tag_configure("mi",     background="#0d2137", foreground=GREEN)
    tabla_tv.tag_configure("top",    foreground=GOLD)
    tabla_tv.tag_configure("normal", foreground=WHITE)

# ══════════════════════════════════════════════════════════
#  EDITOR — LISTA DE EQUIPOS
# ══════════════════════════════════════════════════════════
fel = frames["editor_lista"]
tk.Label(fel, text="✏ EDITOR DE EQUIPOS", font=FT, fg=GREEN, bg=DARK).pack(pady=(20,8))

def agregar_equipo_nuevo():
    liga = estado["liga_actual"]
    if not liga:
        messagebox.showerror("Error","Primero elegí una liga."); return
    nombre = simpledialog.askstring("Nuevo equipo","Nombre del equipo:", parent=root)
    if not nombre: return
    try:
        media = int(simpledialog.askstring("Nuevo equipo","Media del equipo (60-99):", parent=root))
    except (TypeError, ValueError):
        messagebox.showerror("Error","Media inválida."); return
    media = max(60, min(99, media))
    ligas[liga].append(crear_equipo_vacio(nombre.strip(), media))
    guardar_bd_base()
    abrir_editor_lista(estado.get("_editor_volver","equipo_sel"))
    messagebox.showinfo("OK", f"Equipo '{nombre}' creado.")

felbtn_top = tk.Frame(fel, bg=DARK)
felbtn_top.pack(pady=4)
btn(felbtn_top, "➕ Nuevo Equipo", agregar_equipo_nuevo, color=YELLOW, fg=DARK).pack(side="left", padx=6)

frame_el_w = tk.Frame(fel, bg=DARK)
frame_el_w.pack(fill="both", expand=True, padx=24)
sc_el = tk.Scrollbar(frame_el_w)
sc_el.pack(side="right", fill="y")
lista_ed = tk.Listbox(frame_el_w, yscrollcommand=sc_el.set, bg=PANEL, fg=WHITE,
                      font=FM, selectbackground=ACCENT, relief="flat",
                      borderwidth=0, highlightthickness=0)
lista_ed.pack(fill="both", expand=True)
sc_el.config(command=lista_ed.yview)

def ir_editor_equipo():
    liga = estado["liga_actual"]
    if not lista_ed.curselection(): return
    estado["equipo_editor"] = ligas[liga][lista_ed.curselection()[0]]
    cargar_editor_equipo()
    show("editor_equipo")

fel_btn = tk.Frame(fel, bg=DARK)
fel_btn.pack(pady=8)
btn(fel_btn, "✏ Editar Equipo", ir_editor_equipo,
    color=GREEN, fg=DARK).pack(side="left", padx=6)
btn(fel_btn, "◀ Volver",
    lambda: show(estado.get("_editor_volver","equipo_sel")),
    color=ACCENT).pack(side="left", padx=6)

# ══════════════════════════════════════════════════════════
#  EDITOR — DATOS DEL EQUIPO
# ══════════════════════════════════════════════════════════
fee = frames["editor_equipo"]
tk.Label(fee, text="✏ EDITAR EQUIPO", font=FT, fg=GREEN, bg=DARK).pack(pady=(20,10))

fee_form = tk.Frame(fee, bg=PANEL, padx=20, pady=14)
fee_form.pack(padx=30, fill="x")

def make_fee_row(row, label, width=26):
    tk.Label(fee_form, text=label, font=FM, fg=WHITE, bg=PANEL).grid(row=row,column=0,sticky="e",padx=8,pady=5)
    e = tk.Entry(fee_form, width=width, font=FM, bg=DARK, fg=WHITE,
                 insertbackground=WHITE, relief="flat", bd=3)
    e.grid(row=row,column=1,sticky="w",padx=8,pady=5)
    return e

entry_eq_nombre = make_fee_row(0, "Nombre del equipo:")
entry_eq_media  = make_fee_row(1, "Media base (60-99):", width=8)
entry_eq_dt     = make_fee_row(2, "DT del equipo:")

tk.Label(fee_form, text="Reputación DT:", font=FM, fg=WHITE, bg=PANEL).grid(row=3,column=0,sticky="e",padx=8,pady=5)
rep_dt_var = tk.StringVar(value="Regional")
rep_dt_menu = tk.OptionMenu(fee_form, rep_dt_var, *NIVELES_REP)
rep_dt_menu.config(bg=DARK, fg=WHITE, font=FM, relief="flat",
                   highlightthickness=0, activebackground=ACCENT)
rep_dt_menu["menu"].config(bg=DARK, fg=WHITE, font=FM)
rep_dt_menu.grid(row=3,column=1,sticky="w",padx=8)

# Mostrar ID (solo lectura)
lbl_eq_id = tk.Label(fee_form, text="ID: —", font=FS, fg=GRAY, bg=PANEL)
lbl_eq_id.grid(row=4, column=0, columnspan=2, sticky="w", padx=8, pady=2)

def cargar_editor_equipo():
    eq = estado["equipo_editor"]
    entry_eq_nombre.delete(0,tk.END); entry_eq_nombre.insert(0, eq["nombre"])
    entry_eq_media.delete(0,tk.END);  entry_eq_media.insert(0, str(eq["media"]))
    entry_eq_dt.delete(0,tk.END);    entry_eq_dt.insert(0, eq.get("dt",""))
    rep_dt_var.set(eq.get("rep_dt", "Regional"))
    lbl_eq_id.config(text=f"ID: {eq.get('id','—')}")

def guardar_editor_equipo():
    eq = estado["equipo_editor"]
    try:
        media = int(entry_eq_media.get())
    except ValueError:
        messagebox.showerror("Error","Media inválida."); return
    eq["nombre"]  = entry_eq_nombre.get().strip() or eq["nombre"]
    eq["media"]   = max(60, min(99, media))
    eq["dt"]      = entry_eq_dt.get().strip()
    eq["rep_dt"]  = rep_dt_var.get()
    guardar_bd_base()
    abrir_editor_lista(estado.get("_editor_volver","equipo_sel"))
    messagebox.showinfo("Guardado","Equipo guardado en la BD.")

fee_btn = tk.Frame(fee, bg=DARK)
fee_btn.pack(pady=10)
btn(fee_btn, "💾 Guardar",
    guardar_editor_equipo, color=GREEN, fg=DARK).pack(side="left",padx=6)
btn(fee_btn, "👥 Editar Plantilla",
    lambda: [cargar_plantilla(), show("plantilla")], color=YELLOW, fg=DARK).pack(side="left",padx=6)
btn(fee_btn, "🎯 Tácticas del Equipo",
    lambda: abrir_tacticas_editor(estado["equipo_editor"]), color="#6f42c1", fg=WHITE).pack(side="left",padx=6)
btn(fee_btn, "◀ Volver",
    lambda: abrir_editor_lista(estado.get("_editor_volver","equipo_sel")),
    color=ACCENT).pack(side="left",padx=6)

# ══════════════════════════════════════════════════════════
#  PLANTILLA
# ══════════════════════════════════════════════════════════
fp = frames["plantilla"]
tk.Label(fp, text="👥 PLANTILLA", font=FT, fg=GREEN, bg=DARK).pack(pady=(14,4))

fpt = tk.Frame(fp, bg=DARK)
fpt.pack(fill="both", expand=True, padx=14)

cols_p = ("Pos","Nombre","Edad","Media","Potencial","Fatiga","ID")
tabla_p = ttk.Treeview(fpt, columns=cols_p, show="headings", height=13, style="T.Treeview")
anch_p  = {"Pos":55,"Nombre":190,"Edad":50,"Media":55,"Potencial":65,"Fatiga":65,"ID":80}
for c in cols_p:
    tabla_p.heading(c, text=c)
    tabla_p.column(c, width=anch_p[c], anchor="center")
tabla_p.pack(fill="both", expand=True)

fpe = tk.Frame(fp, bg=PANEL, padx=10, pady=8)
fpe.pack(fill="x", padx=14, pady=4)

def pe_lbl(parent,text,row,col):
    tk.Label(parent,text=text,font=FS,fg=WHITE,bg=PANEL).grid(row=row,column=col*2,sticky="e",padx=4)
def pe_ent(parent,width,row,col):
    e = tk.Entry(parent,width=width,font=FS,bg=DARK,fg=WHITE,
                 insertbackground=WHITE,relief="flat",bd=3)
    e.grid(row=row,column=col*2+1,sticky="w",padx=4,pady=3)
    return e

pe_lbl(fpe,"Nombre:",0,0);   ent_pj_nom = pe_ent(fpe,18,0,0)
pe_lbl(fpe,"Posición:",0,1)
pj_pos_var = tk.StringVar(value="DC")
opt_p = tk.OptionMenu(fpe, pj_pos_var, *POSICIONES)
opt_p.config(bg=DARK,fg=WHITE,font=FS,relief="flat",highlightthickness=0,activebackground=ACCENT)
opt_p["menu"].config(bg=DARK,fg=WHITE,font=FS)
opt_p.grid(row=0,column=3,sticky="w",padx=4)

pe_lbl(fpe,"Edad:",   1,0); ent_pj_edad = pe_ent(fpe,5,1,0)
pe_lbl(fpe,"Media:",  1,1); ent_pj_med  = pe_ent(fpe,5,1,1)
pe_lbl(fpe,"Potenc:", 1,2); ent_pj_pot  = pe_ent(fpe,5,1,2)
pe_lbl(fpe,"Fatiga:", 2,0); ent_pj_fat  = pe_ent(fpe,5,2,0)
lbl_pj_id = tk.Label(fpe, text="ID: —", font=FS, fg=GRAY, bg=PANEL)
lbl_pj_id.grid(row=2, column=3, columnspan=3, sticky="w", padx=4)

def cargar_plantilla():
    tabla_p.delete(*tabla_p.get_children())
    if not estado["equipo_editor"]: return
    for j in estado["equipo_editor"]["jugadores"]:
        fat = j.get("fatiga",100)
        tabla_p.insert("","end",
            values=(j["pos"],j["nombre"],j["edad"],j["media"],j["potencial"],
                    f"{fat}%",j.get("id","—")))

def on_sel_jugador(event):
    sel = tabla_p.selection()
    if not sel: return
    idx = tabla_p.index(sel[0])
    estado["jugador_idx"] = idx
    j = estado["equipo_editor"]["jugadores"][idx]
    for e,v in [(ent_pj_nom,j["nombre"]),(ent_pj_edad,str(j["edad"])),
                (ent_pj_med,str(j["media"])),(ent_pj_pot,str(j["potencial"])),
                (ent_pj_fat,str(j.get("fatiga",100)))]:
        e.delete(0,tk.END); e.insert(0,v)
    pj_pos_var.set(j["pos"])
    lbl_pj_id.config(text=f"ID: {j.get('id','—')}")

tabla_p.bind("<<TreeviewSelect>>", on_sel_jugador)

def guardar_jugador_plantilla():
    idx = estado["jugador_idx"]
    if idx is None:
        messagebox.showwarning("Aviso","Seleccioná un jugador primero."); return
    try:
        ed=int(ent_pj_edad.get()); med=int(ent_pj_med.get())
        pot=int(ent_pj_pot.get()); fat=int(ent_pj_fat.get())
    except ValueError:
        messagebox.showerror("Error","Los campos numéricos deben ser números."); return
    j = estado["equipo_editor"]["jugadores"][idx]
    j["nombre"]    = ent_pj_nom.get().strip() or j["nombre"]
    j["pos"]       = pj_pos_var.get()
    j["edad"]      = max(15,min(50,ed))
    j["media"]     = max(1,min(99,med))
    j["potencial"] = max(j["media"],min(99,pot))
    j["fatiga"]    = max(0,min(100,fat))
    estado["jugador_idx"] = None
    if estado["equipo_editor"] is estado["equipo1"]:
        estado["titulares"]=[None]*11; estado["suplentes"]=[]
    recalcular_media_base(estado["equipo_editor"])
    guardar_bd_base()
    cargar_plantilla()

def agregar_jugador_plantilla():
    try:
        ed=int(ent_pj_edad.get()); med=int(ent_pj_med.get()); pot=int(ent_pj_pot.get())
        fat=int(ent_pj_fat.get()) if ent_pj_fat.get() else 100
    except ValueError:
        messagebox.showerror("Error","Completá todos los campos numéricos."); return
    nuevo = {
        "id":        gen_id(),
        "nombre":    ent_pj_nom.get().strip() or "Nuevo",
        "pos":       pj_pos_var.get(),
        "edad":      max(15,min(50,ed)),
        "media":     max(1,min(99,med)),
        "potencial": max(med,min(99,pot)),
        "fatiga":    max(0,min(100,fat)),
        "titular":   False,
    }
    estado["equipo_editor"]["jugadores"].append(nuevo)
    if estado["equipo_editor"] is estado["equipo1"]:
        estado["titulares"]=[None]*11; estado["suplentes"]=[]
    recalcular_media_base(estado["equipo_editor"])
    guardar_bd_base()
    cargar_plantilla()

def eliminar_jugador_plantilla():
    idx = estado["jugador_idx"]
    if idx is None: return
    nom = estado["equipo_editor"]["jugadores"][idx]["nombre"]
    if messagebox.askyesno("Eliminar", f"¿Eliminar a {nom}?"):
        estado["equipo_editor"]["jugadores"].pop(idx)
        estado["jugador_idx"] = None
        if estado["equipo_editor"] is estado["equipo1"]:
            estado["titulares"]=[None]*11; estado["suplentes"]=[]
        recalcular_media_base(estado["equipo_editor"])
        guardar_bd_base()
        cargar_plantilla()

fp_btn = tk.Frame(fp, bg=DARK)
fp_btn.pack(pady=6)
btn(fp_btn,"💾 Guardar",         guardar_jugador_plantilla,  color=GREEN,  fg=DARK).grid(row=0,column=0,padx=4)
btn(fp_btn,"➕ Agregar",         agregar_jugador_plantilla,  color=YELLOW, fg=DARK).grid(row=0,column=1,padx=4)
btn(fp_btn,"🗑 Eliminar",         eliminar_jugador_plantilla, color=RED,    fg=WHITE).grid(row=0,column=2,padx=4)
btn(fp_btn,"◀ Volver al equipo", lambda: show("editor_equipo"), color=ACCENT).grid(row=0,column=3,padx=4)

# ══════════════════════════════════════════════════════════
#  TÁCTICAS — CANCHA INTERACTIVA
# ══════════════════════════════════════════════════════════
ft = frames["tacticas"]
tk.Label(ft, text="🎯 TÁCTICAS", font=FT, fg=YELLOW, bg=DARK).pack(pady=(10,4))

ft_top = tk.Frame(ft, bg=DARK)
ft_top.pack(fill="x", padx=14)
tk.Label(ft_top, text="Formación:", font=FM, fg=WHITE, bg=DARK).pack(side="left", padx=6)
form_var = tk.StringVar(value="4-4-2")
form_menu = tk.OptionMenu(ft_top, form_var, *FORMACIONES.keys(),
                          command=lambda v: cambiar_formacion(v))
form_menu.config(bg=PANEL, fg=WHITE, font=FM, relief="flat",
                 highlightthickness=0, activebackground=ACCENT)
form_menu["menu"].config(bg=PANEL, fg=WHITE, font=FM)
form_menu.pack(side="left")

lbl_instruccion = tk.Label(ft_top, text="← Clic en posición, luego elegí jugador →",
                            font=FS, fg=GRAY, bg=DARK)
lbl_instruccion.pack(side="left", padx=14)

ft_main = tk.Frame(ft, bg=DARK)
ft_main.pack(fill="both", expand=True, padx=10, pady=4)

CW, CH = 360, 480
cancha = tk.Canvas(ft_main, width=CW, height=CH, bg=GRASS1,
                   highlightthickness=2, highlightbackground=LINE)
cancha.pack(side="left", padx=8, pady=4)

ft_right = tk.Frame(ft_main, bg=DARK)
ft_right.pack(side="left", fill="both", expand=True, padx=4)

tk.Label(ft_right, text="PLANTILLA DISPONIBLE", font=("Consolas",10,"bold"), fg=YELLOW, bg=DARK).pack(pady=(4,2))
tk.Label(ft_right, text="Seleccioná posición, luego doble-clic en jugador.",
         font=FS, fg=GRAY, bg=DARK).pack()

ftr_list = tk.Frame(ft_right, bg=DARK)
ftr_list.pack(fill="both", expand=True)
sc_tac = tk.Scrollbar(ftr_list)
sc_tac.pack(side="right", fill="y")
lb_disponibles = tk.Listbox(ftr_list, yscrollcommand=sc_tac.set, bg=PANEL, fg=WHITE,
                             font=FS, selectbackground=ACCENT, relief="flat",
                             borderwidth=0, highlightthickness=0, height=18)
lb_disponibles.pack(fill="both", expand=True)
sc_tac.config(command=lb_disponibles.yview)

tk.Label(ft_right, text="SUPLENTES", font=("Consolas",10,"bold"), fg=GRAY, bg=DARK).pack(pady=(8,2))
lb_suplentes = tk.Listbox(ft_right, bg=PANEL, fg=GRAY, font=FS,
                           selectbackground=ACCENT, relief="flat",
                           borderwidth=0, highlightthickness=0, height=6)
lb_suplentes.pack(fill="x")

def toggle_suplente():
    eq = estado["equipo1"]
    if not eq or not lb_disponibles.curselection(): return
    idx = lb_disponibles.curselection()[0]
    jugadores_disp = [j for j in eq["jugadores"] if j not in estado["titulares"]]
    j = jugadores_disp[idx]
    if j in estado["suplentes"]:
        estado["suplentes"].remove(j)
    else:
        if len(estado["suplentes"]) < 7:
            estado["suplentes"].append(j)
    refrescar_lista_disponibles()
    refrescar_suplentes()

btn(ft_right, "↕ Suplente", toggle_suplente, color=PANEL2, fg=WHITE).pack(pady=3)

ft_bot = tk.Frame(ft, bg=DARK)
ft_bot.pack(pady=6)
btn(ft_bot,"✔ Confirmar 11", lambda: confirmar_tacticas(), color=GREEN,  fg=DARK).pack(side="left",padx=6)
btn(ft_bot,"🔄 Auto-11",     lambda: auto_once(),           color=ACCENT).pack(side="left",padx=6)
btn(ft_bot,"🗑 Limpiar",     lambda: limpiar_tacticas(),    color=RED,    fg=WHITE).pack(side="left",padx=6)
btn(ft_bot,"◀ Volver",       lambda: show("juego"),          color=PANEL2).pack(side="left",padx=6)

pos_sel_idx  = [None]
circulos_ids = []

def dibujar_cancha():
    cancha.delete("all")
    for i in range(0, CH, 40):
        color = GRASS1 if (i//40)%2==0 else GRASS2
        cancha.create_rectangle(0,i,CW,i+40,fill=color,outline="")
    m = 18
    cancha.create_rectangle(m,m,CW-m,CH-m,outline=LINE,width=2)
    cancha.create_line(m,CH//2,CW-m,CH//2,fill=LINE,width=1)
    cancha.create_oval(CW//2-40,CH//2-40,CW//2+40,CH//2+40,outline=LINE,width=1)
    cancha.create_oval(CW//2-3,CH//2-3,CW//2+3,CH//2+3,fill=LINE,outline="")
    cancha.create_rectangle(CW//2-70,m,CW//2+70,m+80,outline=LINE,width=1)
    cancha.create_rectangle(CW//2-70,CH-m-80,CW//2+70,CH-m,outline=LINE,width=1)
    dibujar_posiciones()

def dibujar_posiciones():
    global circulos_ids
    circulos_ids = []
    forma     = form_var.get()
    pos_xy    = POSICIONES_TACTICAS.get(forma, POSICIONES_TACTICAS["4-4-2"])
    etiquetas = ETIQUETAS_FORMACION.get(forma, [])
    titulares = estado["titulares"]
    for i, (px,py) in enumerate(pos_xy):
        x = CW*px/100; y = CH*py/100
        sel     = (pos_sel_idx[0] == i)
        j_tit   = titulares[i] if i < len(titulares) else None
        fat     = j_tit.get("fatiga",100) if j_tit else 100
        # Color del círculo según fatiga si hay jugador
        if j_tit:
            color_c = (GREEN if fat>=80 else YELLOW if fat>=60 else GOLD if fat>=40 else RED)
        else:
            color_c = ACCENT if sel else PANEL2
        border  = YELLOW if sel else (GREEN if j_tit else "#aaaaaa")
        r = 22
        cid = cancha.create_oval(x-r,y-r,x+r,y+r,fill=color_c,outline=border,width=2)
        etiq = etiquetas[i] if i < len(etiquetas) else str(i+1)
        if j_tit:
            nombre_corto = j_tit["nombre"].split()[0][:8]
            mfat         = media_con_fatiga(j_tit)
            cancha.create_text(x,y-6,text=nombre_corto,font=("Consolas",7,"bold"),fill=WHITE)
            cancha.create_text(x,y+6,text=f"{etiq} {mfat}",font=("Consolas",7),fill=DARK)
        else:
            cancha.create_text(x,y,text=etiq,font=("Consolas",9,"bold"),fill=WHITE)
        circulos_ids.append((cid,x,y,r,i))

_pending_click = [None]

def on_click_cancha(event):
    def do_click():
        _pending_click[0] = None
        for cid,x,y,r,idx in circulos_ids:
            dist = ((event.x-x)**2+(event.y-y)**2)**0.5
            if dist <= r:
                pos_sel_idx[0] = idx
                lbl_instruccion.config(text=f"Posición {idx+1} seleccionada — elegí jugador →",fg=YELLOW)
                dibujar_posiciones(); return
        pos_sel_idx[0] = None
        lbl_instruccion.config(text="Clic en una posición, luego doble-clic en el jugador",fg=GRAY)
        dibujar_posiciones()
    _pending_click[0] = cancha.after(180, do_click)

def on_doble_clic_cancha(event):
    if _pending_click[0]:
        cancha.after_cancel(_pending_click[0]); _pending_click[0]=None
    for cid,x,y,r,idx in circulos_ids:
        dist = ((event.x-x)**2+(event.y-y)**2)**0.5
        if dist<=r and idx < len(estado["titulares"]) and estado["titulares"][idx] is not None:
            estado["titulares"][idx]=None
            refrescar_lista_disponibles(); dibujar_posiciones()
            lbl_instruccion.config(text="Jugador quitado",fg=GRAY); return

def on_doble_clic_jugador(event):
    if pos_sel_idx[0] is None:
        lbl_instruccion.config(text="Primero hacé clic en una posición de la cancha",fg=RED); return
    if not lb_disponibles.curselection(): return
    eq = estado["equipo1"]
    jugadores_disp = [j for j in eq["jugadores"] if j not in estado["titulares"]]
    idx_j = lb_disponibles.curselection()[0]
    if idx_j >= len(jugadores_disp): return
    jugador = jugadores_disp[idx_j]
    estado["titulares"][pos_sel_idx[0]] = jugador
    pos_sel_idx[0] = None
    lbl_instruccion.config(text="Jugador asignado!",fg=GREEN)
    refrescar_lista_disponibles(); dibujar_posiciones()

def asignar_con_enter(event):
    on_doble_clic_jugador(event)

cancha.bind("<Button-1>", on_click_cancha)
cancha.bind("<Double-Button-1>", on_doble_clic_cancha)
lb_disponibles.bind("<Double-Button-1>", on_doble_clic_jugador)
lb_disponibles.bind("<Return>", asignar_con_enter)

def refrescar_lista_disponibles():
    lb_disponibles.delete(0,tk.END)
    eq = estado["equipo1"]
    if not eq: return
    jugadores_disp = [j for j in eq["jugadores"] if j not in estado["titulares"]]
    for j in sorted(jugadores_disp, key=lambda x: x["media"], reverse=True):
        fat = j.get("fatiga",100)
        ico = "🟢" if fat>=80 else "🟡" if fat>=60 else "🟠" if fat>=40 else "🔴"
        sup = " [SUP]" if j in estado["suplentes"] else ""
        lb_disponibles.insert(tk.END,
            f" {j['pos']:5} {j['nombre'][:14]:14} {media_con_fatiga(j)} {ico}{fat}%{sup}")

def refrescar_suplentes():
    lb_suplentes.delete(0,tk.END)
    for j in estado["suplentes"]:
        fat = j.get("fatiga",100)
        ico = "🟢" if fat>=80 else "🟡" if fat>=60 else "🟠" if fat>=40 else "🔴"
        lb_suplentes.insert(tk.END, f" {j['pos']:5} {j['nombre'][:12]:12} {media_con_fatiga(j)} {ico}{fat}%")

def cambiar_formacion(forma):
    estado["formacion"]=forma; estado["titulares"]=[None]*11
    refrescar_lista_disponibles(); dibujar_posiciones()

def auto_once():
    eq = estado["equipo1"]
    if not eq: return
    estado["titulares"]=[None]*11
    once = once_titular(eq)
    for i,j in enumerate(once[:11]):
        estado["titulares"][i] = j
    refrescar_lista_disponibles(); dibujar_posiciones()
    lbl_instruccion.config(text="✔ Once automático cargado",fg=GREEN)

def limpiar_tacticas():
    estado["titulares"]=[None]*11; estado["suplentes"]=[]
    pos_sel_idx[0]=None
    refrescar_lista_disponibles(); refrescar_suplentes(); dibujar_posiciones()

def confirmar_tacticas():
    asignados = [j for j in estado["titulares"] if j is not None]
    if len(asignados) < 11:
        messagebox.showwarning("Incompleto",f"Solo tenés {len(asignados)}/11 jugadores asignados.")
    actualizar_ui_juego()
    messagebox.showinfo("Tácticas","Once guardado. ¡A jugar!")
    show("juego")

def abrir_tacticas():
    eq = estado["equipo1"]
    if not eq:
        messagebox.showerror("Error","Primero elegí un equipo."); return
    if len(estado["titulares"]) != 11:
        estado["titulares"]=[None]*11
    form_var.set(estado["formacion"])
    refrescar_lista_disponibles(); refrescar_suplentes(); dibujar_cancha()
    show("tacticas")

# ══════════════════════════════════════════════════════════
#  TÁCTICAS DEL EDITOR — pantalla independiente
# ══════════════════════════════════════════════════════════
fte = frames["tacticas_editor"]
tk.Label(fte, text="🎯 TÁCTICAS DEL EQUIPO", font=FT, fg=YELLOW, bg=DARK).pack(pady=(8,2))

# ── Barra superior: formación + nombre equipo ─────────────
fte_top = tk.Frame(fte, bg=DARK)
fte_top.pack(fill="x", padx=12, pady=2)

lbl_fte_equipo = tk.Label(fte_top, text="", font=FM, fg=GOLD, bg=DARK)
lbl_fte_equipo.pack(side="left", padx=8)

tk.Label(fte_top, text="Formación:", font=FM, fg=WHITE, bg=DARK).pack(side="left", padx=6)
fte_form_var = tk.StringVar(value="4-4-2")
fte_form_menu = tk.OptionMenu(fte_top, fte_form_var, *FORMACIONES.keys(),
                              command=lambda v: _fte_cambiar_formacion(v))
fte_form_menu.config(bg=PANEL, fg=WHITE, font=FM, relief="flat",
                     highlightthickness=0, activebackground=ACCENT)
fte_form_menu["menu"].config(bg=PANEL, fg=WHITE, font=FM)
fte_form_menu.pack(side="left")

lbl_fte_instruccion = tk.Label(fte_top, text="Clic en posición → elegí jugador",
                                font=FS, fg=GRAY, bg=DARK)
lbl_fte_instruccion.pack(side="left", padx=12)

# ── Cuerpo: cancha + panel derecho ───────────────────────
fte_main = tk.Frame(fte, bg=DARK)
fte_main.pack(fill="both", expand=True, padx=8, pady=2)

# Cancha
CWE, CHE = 340, 450
cancha_ed = tk.Canvas(fte_main, width=CWE, height=CHE, bg=GRASS1,
                      highlightthickness=2, highlightbackground=LINE)
cancha_ed.pack(side="left", padx=6, pady=2)

# Panel derecho
fte_right = tk.Frame(fte_main, bg=DARK)
fte_right.pack(side="left", fill="both", expand=True, padx=4)

# Leyenda de colores
fte_leyenda = tk.Frame(fte_right, bg=DARK)
fte_leyenda.pack(fill="x", pady=(4,2))
tk.Label(fte_leyenda, text="■", fg="#1f6feb", bg=DARK, font=("Consolas",14,"bold")).grid(row=0,column=0,padx=2)
tk.Label(fte_leyenda, text="Titular", fg=WHITE, bg=DARK, font=FS).grid(row=0,column=1,padx=2)
tk.Label(fte_leyenda, text="■", fg=GOLD, bg=DARK, font=("Consolas",14,"bold")).grid(row=0,column=2,padx=6)
tk.Label(fte_leyenda, text="Suplente", fg=WHITE, bg=DARK, font=FS).grid(row=0,column=3,padx=2)
tk.Label(fte_leyenda, text="■", fg=GRAY, bg=DARK, font=("Consolas",14,"bold")).grid(row=0,column=4,padx=6)
tk.Label(fte_leyenda, text="Reserva", fg=WHITE, bg=DARK, font=FS).grid(row=0,column=5,padx=2)

# Tabs de lista
fte_tabs = tk.Frame(fte_right, bg=DARK)
fte_tabs.pack(fill="x", pady=(4,0))
lbl_tab_disp = tk.Label(fte_tabs, text="Disponibles", font=FS, fg=WHITE,
                         bg=ACCENT, padx=8, pady=3, cursor="hand2")
lbl_tab_disp.grid(row=0,column=0,padx=2)
lbl_tab_sup  = tk.Label(fte_tabs, text="Suplentes (0/9)", font=FS, fg=GRAY,
                         bg=PANEL2, padx=8, pady=3, cursor="hand2")
lbl_tab_sup.grid(row=0,column=1,padx=2)
lbl_tab_res  = tk.Label(fte_tabs, text="Reserva", font=FS, fg=GRAY,
                         bg=PANEL2, padx=8, pady=3, cursor="hand2")
lbl_tab_res.grid(row=0,column=2,padx=2)

# Lista de jugadores (panel)
fte_list_frame = tk.Frame(fte_right, bg=DARK)
fte_list_frame.pack(fill="both", expand=True)
sc_fte = tk.Scrollbar(fte_list_frame)
sc_fte.pack(side="right", fill="y")
lb_fte_jugadores = tk.Listbox(fte_list_frame, yscrollcommand=sc_fte.set,
                               bg=PANEL, fg=WHITE, font=FS,
                               selectbackground=ACCENT, relief="flat",
                               borderwidth=0, highlightthickness=0, height=16)
lb_fte_jugadores.pack(fill="both", expand=True)
sc_fte.config(command=lb_fte_jugadores.yview)

lbl_fte_hint = tk.Label(fte_right,
    text="• Doble-clic en disponible → asigna a posición seleccionada\n"
         "• Doble-clic en suplente  → quita de suplentes\n"
         "• Doble-clic en cancha    → quita titular\n"
         "• Botón [S] → marcar/desmarcar suplente",
    font=("Consolas",8), fg=GRAY, bg=DARK, justify="left")
lbl_fte_hint.pack(pady=4)

# Botones de acción
fte_acc = tk.Frame(fte_right, bg=DARK)
fte_acc.pack(fill="x", pady=2)
btn(fte_acc, "S± Suplente",  lambda: _fte_toggle_suplente(),  color=GOLD,  fg=DARK, font=FS).grid(row=0,column=0,padx=3,pady=2)
btn(fte_acc, "🔄 Auto-11",   lambda: _fte_auto_once(),        color=ACCENT, font=FS).grid(row=0,column=1,padx=3,pady=2)
btn(fte_acc, "🗑 Limpiar",   lambda: _fte_limpiar(),          color=RED, fg=WHITE, font=FS).grid(row=0,column=2,padx=3,pady=2)

# Botones inferiores
fte_bot = tk.Frame(fte, bg=DARK)
fte_bot.pack(pady=6)
btn(fte_bot, "💾 Guardar Tácticas", lambda: _fte_confirmar(), color=GREEN, fg=DARK).pack(side="left",padx=8)
btn(fte_bot, "◀ Volver",            lambda: show("editor_equipo"), color=PANEL2).pack(side="left",padx=8)

# ── Variables internas ────────────────────────────────────
_fte_circulos = []
_fte_click_pending = [None]

# ── Dibujo de cancha ──────────────────────────────────────
def _fte_dibujar_cancha():
    cancha_ed.delete("all")
    for i in range(0, CHE, 40):
        color = GRASS1 if (i//40)%2==0 else GRASS2
        cancha_ed.create_rectangle(0,i,CWE,i+40,fill=color,outline="")
    m = 16
    cancha_ed.create_rectangle(m,m,CWE-m,CHE-m,outline=LINE,width=2)
    cancha_ed.create_line(m,CHE//2,CWE-m,CHE//2,fill=LINE,width=1)
    cancha_ed.create_oval(CWE//2-38,CHE//2-38,CWE//2+38,CHE//2+38,outline=LINE,width=1)
    cancha_ed.create_oval(CWE//2-3,CHE//2-3,CWE//2+3,CHE//2+3,fill=LINE,outline="")
    cancha_ed.create_rectangle(CWE//2-65,m,CWE//2+65,m+72,outline=LINE,width=1)
    cancha_ed.create_rectangle(CWE//2-65,CHE-m-72,CWE//2+65,CHE-m,outline=LINE,width=1)
    _fte_dibujar_posiciones()

def _fte_dibujar_posiciones():
    global _fte_circulos
    _fte_circulos = []
    forma     = fte_form_var.get()
    pos_xy    = POSICIONES_TACTICAS.get(forma, POSICIONES_TACTICAS["4-4-2"])
    etiquetas = ETIQUETAS_FORMACION.get(forma, [])
    titulares = _tac_ed["titulares"]
    pos_sel   = _tac_ed["pos_sel"]

    for i, (px, py) in enumerate(pos_xy):
        x = CWE * px / 100
        y = CHE * py / 100
        j_tit = titulares[i] if i < len(titulares) else None
        sel   = (pos_sel == i)
        r     = 21

        if j_tit:
            # Titular → azul (ACCENT), borde amarillo si seleccionado
            color_c = ACCENT
            border  = YELLOW if sel else WHITE
        else:
            # Posición vacía → verde oscuro si sel, gris si no
            color_c = "#0d3a6e" if sel else "#2a2a3a"
            border  = YELLOW if sel else "#555566"

        cid = cancha_ed.create_oval(x-r, y-r, x+r, y+r,
                                    fill=color_c, outline=border, width=2)
        etiq = etiquetas[i] if i < len(etiquetas) else str(i+1)

        if j_tit:
            nombre_corto = j_tit["nombre"].split()[0][:8]
            mfat = media_con_fatiga(j_tit)
            fat  = j_tit.get("fatiga", 100)
            ico  = "●" if fat >= 80 else "◑" if fat >= 60 else "○"
            cancha_ed.create_text(x, y-6, text=nombre_corto,
                                  font=("Consolas",7,"bold"), fill=WHITE)
            cancha_ed.create_text(x, y+6, text=f"{etiq} {mfat}{ico}",
                                  font=("Consolas",7), fill="#ccddff")
        else:
            cancha_ed.create_text(x, y, text=etiq,
                                  font=("Consolas",9,"bold"), fill="#8888aa")

        _fte_circulos.append((cid, x, y, r, i))

# ── Eventos de cancha ─────────────────────────────────────
def _fte_on_click(event):
    def do_click():
        _fte_click_pending[0] = None
        for cid, x, y, r, idx in _fte_circulos:
            if ((event.x-x)**2 + (event.y-y)**2)**0.5 <= r:
                _tac_ed["pos_sel"] = idx
                lbl_fte_instruccion.config(
                    text=f"Posición {idx+1} seleccionada → elegí jugador", fg=YELLOW)
                _fte_dibujar_posiciones()
                return
        _tac_ed["pos_sel"] = None
        lbl_fte_instruccion.config(
            text="Clic en posición → elegí jugador", fg=GRAY)
        _fte_dibujar_posiciones()
    _fte_click_pending[0] = cancha_ed.after(180, do_click)

def _fte_on_doble_clic_cancha(event):
    if _fte_click_pending[0]:
        cancha_ed.after_cancel(_fte_click_pending[0])
        _fte_click_pending[0] = None
    for cid, x, y, r, idx in _fte_circulos:
        if ((event.x-x)**2 + (event.y-y)**2)**0.5 <= r:
            if idx < len(_tac_ed["titulares"]) and _tac_ed["titulares"][idx]:
                _tac_ed["titulares"][idx] = None
                _tac_ed["pos_sel"] = None
                lbl_fte_instruccion.config(text="Jugador quitado de titulares", fg=GRAY)
                _fte_refrescar_lista()
                _fte_dibujar_posiciones()
            return

def _fte_on_doble_clic_jugador(event):
    modo = _tac_ed["modo_lista"]
    if not lb_fte_jugadores.curselection(): return

    if modo == "disponibles":
        # Asignar a posición seleccionada
        pos = _tac_ed["pos_sel"]
        if pos is None:
            lbl_fte_instruccion.config(
                text="Primero hacé clic en una posición de la cancha", fg=RED)
            return
        disp = sorted(_tac_ed_get_disponibles(),
                      key=lambda j: j["media"], reverse=True)
        idx_j = lb_fte_jugadores.curselection()[0]
        if idx_j >= len(disp): return
        jugador = disp[idx_j]
        # Si el jugador era suplente, sacarlo de suplentes
        if jugador in _tac_ed["suplentes"]:
            _tac_ed["suplentes"].remove(jugador)
        _tac_ed["titulares"][pos] = jugador
        _tac_ed["pos_sel"] = None
        lbl_fte_instruccion.config(text=f"✔ {jugador['nombre']} asignado", fg=GREEN)

    elif modo == "suplentes":
        # Doble-clic en suplente = quitarlo
        idx_j = lb_fte_jugadores.curselection()[0]
        if idx_j < len(_tac_ed["suplentes"]):
            j = _tac_ed["suplentes"][idx_j]
            _tac_ed["suplentes"].remove(j)
            lbl_fte_instruccion.config(text=f"{j['nombre']} quitado de suplentes", fg=GRAY)

    elif modo == "reserva":
        # Doble-clic en reserva = asignar como suplente
        reserva = sorted(_tac_ed_get_reserva(),
                         key=lambda j: j["media"], reverse=True)
        idx_j = lb_fte_jugadores.curselection()[0]
        if idx_j >= len(reserva): return
        j = reserva[idx_j]
        if len(_tac_ed["suplentes"]) < 9:
            _tac_ed["suplentes"].append(j)
            lbl_fte_instruccion.config(text=f"{j['nombre']} → suplente", fg=GOLD)
        else:
            lbl_fte_instruccion.config(text="Máximo 9 suplentes", fg=RED)

    _fte_refrescar_lista()
    _fte_actualizar_tabs()
    _fte_dibujar_posiciones()

cancha_ed.bind("<Button-1>",        _fte_on_click)
cancha_ed.bind("<Double-Button-1>", _fte_on_doble_clic_cancha)
lb_fte_jugadores.bind("<Double-Button-1>", _fte_on_doble_clic_jugador)
lb_fte_jugadores.bind("<Return>",          _fte_on_doble_clic_jugador)

# ── Refrescar lista según tab activo ──────────────────────
def _fte_refrescar_lista():
    lb_fte_jugadores.delete(0, tk.END)
    modo = _tac_ed["modo_lista"]

    if modo == "disponibles":
        jugadores = sorted(_tac_ed_get_disponibles(),
                           key=lambda j: j["media"], reverse=True)
        for j in jugadores:
            fat = j.get("fatiga",100)
            ico = "🟢" if fat>=80 else "🟡" if fat>=60 else "🟠" if fat>=40 else "🔴"
            es_sup = " [SUP]" if j in _tac_ed["suplentes"] else ""
            lb_fte_jugadores.insert(tk.END,
                f" {j['pos']:5} {j['nombre'][:15]:15} {media_con_fatiga(j):2}{ico}{fat}%{es_sup}")

    elif modo == "suplentes":
        for j in _tac_ed["suplentes"]:
            fat = j.get("fatiga",100)
            ico = "🟢" if fat>=80 else "🟡" if fat>=60 else "🟠" if fat>=40 else "🔴"
            lb_fte_jugadores.insert(tk.END,
                f" {j['pos']:5} {j['nombre'][:15]:15} {media_con_fatiga(j):2}{ico}{fat}%")

    elif modo == "reserva":
        jugadores = sorted(_tac_ed_get_reserva(),
                           key=lambda j: j["media"], reverse=True)
        for j in jugadores:
            fat = j.get("fatiga",100)
            lb_fte_jugadores.insert(tk.END,
                f" {j['pos']:5} {j['nombre'][:15]:15} {media_con_fatiga(j):2} {fat}%")

def _fte_actualizar_tabs():
    n_sup = len(_tac_ed["suplentes"])
    n_tit = sum(1 for j in _tac_ed["titulares"] if j)
    modo  = _tac_ed["modo_lista"]
    configs = {
        "disponibles": (lbl_tab_disp, f"Disponibles ({11-n_tit} libres)"),
        "suplentes":   (lbl_tab_sup,  f"Suplentes ({n_sup}/9)"),
        "reserva":     (lbl_tab_res,  "Reserva"),
    }
    for key, (widget, texto) in configs.items():
        activo = (key == modo)
        widget.config(
            text=texto,
            bg=ACCENT if activo else PANEL2,
            fg=WHITE if activo else GRAY)

def _fte_set_tab(modo):
    _tac_ed["modo_lista"] = modo
    _fte_refrescar_lista()
    _fte_actualizar_tabs()

lbl_tab_disp.bind("<Button-1>", lambda e: _fte_set_tab("disponibles"))
lbl_tab_sup.bind("<Button-1>",  lambda e: _fte_set_tab("suplentes"))
lbl_tab_res.bind("<Button-1>",  lambda e: _fte_set_tab("reserva"))

# ── Acciones ──────────────────────────────────────────────
def _fte_toggle_suplente():
    """Marca/desmarca el jugador seleccionado en la lista como suplente."""
    if not lb_fte_jugadores.curselection(): return
    modo = _tac_ed["modo_lista"]
    idx_j = lb_fte_jugadores.curselection()[0]

    if modo == "disponibles":
        disp = sorted(_tac_ed_get_disponibles(),
                      key=lambda j: j["media"], reverse=True)
        if idx_j >= len(disp): return
        j = disp[idx_j]
        if j in _tac_ed["suplentes"]:
            _tac_ed["suplentes"].remove(j)
            lbl_fte_instruccion.config(text=f"{j['nombre']} quitado de suplentes", fg=GRAY)
        else:
            if len(_tac_ed["suplentes"]) < 9:
                _tac_ed["suplentes"].append(j)
                lbl_fte_instruccion.config(text=f"{j['nombre']} → suplente", fg=GOLD)
            else:
                lbl_fte_instruccion.config(text="Máximo 9 suplentes", fg=RED)
    elif modo == "suplentes":
        if idx_j < len(_tac_ed["suplentes"]):
            j = _tac_ed["suplentes"].pop(idx_j)
            lbl_fte_instruccion.config(text=f"{j['nombre']} quitado", fg=GRAY)
    elif modo == "reserva":
        reserva = sorted(_tac_ed_get_reserva(),
                         key=lambda j: j["media"], reverse=True)
        if idx_j >= len(reserva): return
        j = reserva[idx_j]
        if len(_tac_ed["suplentes"]) < 9:
            _tac_ed["suplentes"].append(j)
            lbl_fte_instruccion.config(text=f"{j['nombre']} → suplente", fg=GOLD)

    _fte_refrescar_lista()
    _fte_actualizar_tabs()
    _fte_dibujar_posiciones()

def _fte_auto_once():
    eq = _tac_ed["eq"]
    if not eq: return
    _tac_ed["titulares"] = [None]*11
    jugadores = sorted(eq.get("jugadores",[]), key=lambda j: j["media"], reverse=True)
    for i, j in enumerate(jugadores[:11]):
        _tac_ed["titulares"][i] = j
    lbl_fte_instruccion.config(text="✔ Once automático cargado", fg=GREEN)
    _fte_refrescar_lista()
    _fte_actualizar_tabs()
    _fte_dibujar_posiciones()

def _fte_limpiar():
    _tac_ed["titulares"] = [None]*11
    _tac_ed["suplentes"] = []
    _tac_ed["pos_sel"]   = None
    lbl_fte_instruccion.config(text="Cancha limpia", fg=GRAY)
    _fte_refrescar_lista()
    _fte_actualizar_tabs()
    _fte_dibujar_posiciones()

def _fte_cambiar_formacion(forma):
    _tac_ed["formacion"] = forma
    _tac_ed["titulares"] = [None]*11
    _fte_refrescar_lista()
    _fte_dibujar_posiciones()

def _fte_confirmar():
    n_tit = sum(1 for j in _tac_ed["titulares"] if j)
    if n_tit < 11:
        if not messagebox.askyesno("Incompleto",
                f"Solo tenés {n_tit}/11 titulares. ¿Guardar igual?"):
            return
    guardar_tacticas_en_equipo()
    messagebox.showinfo("Guardado","Tácticas guardadas en el equipo.")
    show("editor_equipo")

def abrir_tacticas_editor(eq):
    """Punto de entrada: carga el equipo y muestra la pantalla."""
    cargar_tacticas_desde_equipo(eq)
    lbl_fte_equipo.config(text=f"Equipo: {eq['nombre']}")
    fte_form_var.set(_tac_ed["formacion"])
    _tac_ed["modo_lista"] = "disponibles"
    lbl_fte_instruccion.config(text="Clic en posición → elegí jugador", fg=GRAY)
    _fte_refrescar_lista()
    _fte_actualizar_tabs()
    _fte_dibujar_cancha()
    show("tacticas_editor")

# ══════════════════════════════════════════════════════════
#  ARRANQUE
# ══════════════════════════════════════════════════════════
cargar_lista_continentes()
mostrar_inicio()

root.mainloop()
