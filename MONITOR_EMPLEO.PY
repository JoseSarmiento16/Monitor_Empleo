import requests
import json
import os
from datetime import datetime, timedelta
from config import TOKEN, CHAT_ID, ADZUNA_APP_ID, ADZUNA_API_KEY, JOOBLE_API_KEY

HISTORIAL_FILE = "historial.json"
DIAS_MAX_ANTIGUEDAD = 30

PALABRAS_NIVEL = [
    "junior", "becario", "prácticas", "trainee",
    "sin experiencia", "primer empleo", "recién titulado",
    "jr", "entry level", "graduate"
]

PALABRAS_TECNOLOGIA = [
    "python", "flutter", "dart", "java", "javascript",
    "android", "kotlin", "sql", "git", "dam", "daw",
    "desarrollo web", "mobile", "app", "backend", "frontend",
    "desarrollo", "programador", "desarrollador"
]

# --- HISTORIAL ---
def cargar_historial():
    try:
        if os.path.exists(HISTORIAL_FILE):
            with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        print(f"Error cargando historial: {e}")
    return []

def guardar_historial(historial):
    try:
        with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
            json.dump(historial, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error guardando historial: {e}")

# --- FILTRO DE ANTIGÜEDAD ---
def es_oferta_reciente(fecha_str):
    if not fecha_str:
        return True  # si no tiene fecha, la incluimos
    try:
        fecha = datetime.strptime(fecha_str, "%d/%m/%Y")
        diferencia = datetime.now() - fecha
        return diferencia.days <= DIAS_MAX_ANTIGUEDAD
    except:
        return True

# --- TELEGRAM ---
def enviar_telegram(mensaje):
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        response = requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": mensaje,
            "parse_mode": "HTML"
        })
        if response.status_code != 200:
            print(f"Error Telegram: {response.text}")
    except Exception as e:
        print(f"Error enviando Telegram: {e}")

# --- ADZUNA ---
def buscar_adzuna(ubicacion, descripcion_ubicacion):
    try:
        url = "https://api.adzuna.com/v1/api/jobs/es/search/1"
        params = {
            "app_id": ADZUNA_APP_ID,
            "app_key": ADZUNA_API_KEY,
            "results_per_page": 50,
            "what": "desarrollador programador junior",
            "where": ubicacion,
            "content-type": "application/json"
        }
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        ofertas = []
        for oferta in data.get("results", []):
            titulo = oferta["title"].lower()
            descripcion = oferta["description"].lower()
            texto = titulo + " " + descripcion
            es_junior = any(p in texto for p in PALABRAS_NIVEL)
            es_relevante = any(p in texto for p in PALABRAS_TECNOLOGIA)
            if es_junior and es_relevante:
                salario = ""
                if oferta.get("salary_min") and oferta.get("salary_max"):
                    salario = f"{int(oferta['salary_min'])}€ - {int(oferta['salary_max'])}€"
                elif oferta.get("salary_min"):
                    salario = f"Desde {int(oferta['salary_min'])}€"
                fecha = ""
                if oferta.get("created"):
                    try:
                        fecha = datetime.strptime(
                            oferta["created"][:10], "%Y-%m-%d"
                        ).strftime("%d/%m/%Y")
                    except:
                        fecha = ""
                if not es_oferta_reciente(fecha):
                    print(f"Descartada por antigua: {oferta['title']} ({fecha})")
                    continue
                ofertas.append({
                    "titulo": oferta["title"],
                    "empresa": oferta["company"].get("display_name", "No especificado"),
                    "ubicacion": oferta["location"]["display_name"],
                    "url": oferta["redirect_url"],
                    "salario": salario,
                    "fecha": fecha,
                    "tipo": descripcion_ubicacion,
                    "fuente": "Adzuna"
                })
        print(f"Adzuna {ubicacion}: {len(ofertas)} ofertas válidas")
        return ofertas
    except requests.exceptions.Timeout:
        print(f"Timeout en Adzuna {ubicacion}")
        return []
    except requests.exceptions.ConnectionError:
        print(f"Error de conexión en Adzuna {ubicacion}")
        return []
    except Exception as e:
        print(f"Error inesperado Adzuna {ubicacion}: {e}")
        return []

# --- JOOBLE ---
def buscar_jooble(keywords, ubicacion, descripcion_ubicacion):
    try:
        url = f"https://es.jooble.org/api/{JOOBLE_API_KEY}"
        payload = {
            "keywords": keywords,
            "location": ubicacion,
            "page": "1"
        }
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        ofertas = []
        for oferta in data.get("jobs", []):
            titulo = oferta.get("title", "").lower()
            descripcion = oferta.get("snippet", "").lower()
            texto = titulo + " " + descripcion
            es_junior = any(p in texto for p in PALABRAS_NIVEL)
            es_relevante = any(p in texto for p in PALABRAS_TECNOLOGIA)
            if es_junior and es_relevante:
                salario = oferta.get("salary", "")
                fecha = ""
                if oferta.get("updated"):
                    try:
                        fecha = datetime.strptime(
                            oferta["updated"][:10], "%Y-%m-%d"
                        ).strftime("%d/%m/%Y")
                    except:
                        fecha = ""
                if not es_oferta_reciente(fecha):
                    print(f"Descartada por antigua: {oferta.get('title')} ({fecha})")
                    continue
                ofertas.append({
                    "titulo": oferta.get("title", "Sin título"),
                    "empresa": oferta.get("company", "No especificado"),
                    "ubicacion": oferta.get("location", ubicacion),
                    "url": oferta.get("link", ""),
                    "salario": salario,
                    "fecha": fecha,
                    "tipo": descripcion_ubicacion,
                    "fuente": "Jooble"
                })
        print(f"Jooble {ubicacion}: {len(ofertas)} ofertas válidas")
        return ofertas
    except requests.exceptions.Timeout:
        print(f"Timeout en Jooble {ubicacion}")
        return []
    except requests.exceptions.ConnectionError:
        print(f"Error de conexión en Jooble {ubicacion}")
        return []
    except Exception as e:
        print(f"Error inesperado Jooble {ubicacion}: {e}")
        return []

# --- MAIN ---
def main():
    print(f"\n🔍 Iniciando búsqueda — {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
    historial = cargar_historial()

    todas_raw = (
        buscar_adzuna("Madrid", "Madrid") +
        buscar_adzuna("remote", "Remoto") +
        buscar_jooble("programador junior desarrollador", "Madrid", "Madrid") +
        buscar_jooble("programador junior desarrollador", "remoto", "Remoto")
    )

    titulos_vistos = set(historial)
    nuevas_ofertas = []
    madrid_count = 0
    remoto_count = 0

    for oferta in todas_raw:
        titulo = oferta["titulo"].lower().strip()
        if titulo not in titulos_vistos:
            titulos_vistos.add(titulo)
            nuevas_ofertas.append(oferta)
            if oferta["tipo"] == "Madrid":
                madrid_count += 1
            else:
                remoto_count += 1

    print(f"\nTotal nuevas ofertas únicas: {len(nuevas_ofertas)}")
    guardar_historial(list(titulos_vistos))

    if not nuevas_ofertas:
        enviar_telegram(
            f"📋 <b>Resumen diario — {datetime.now().strftime('%d/%m/%Y')}</b>\n\n"
            "No se encontraron ofertas nuevas hoy. ¡Mañana habrá más!"
        )
        return

    mensaje = (
        f"📋 <b>Resumen diario — {datetime.now().strftime('%d/%m/%Y')}</b>\n"
        f"🔎 {len(nuevas_ofertas)} ofertas nuevas encontradas\n"
        f"📍 Madrid: {madrid_count} | 🌐 Remoto: {remoto_count}\n\n"
    )

    for oferta in nuevas_ofertas[:10]:
        mensaje += f"🔹 <b>{oferta['titulo']}</b>\n"
        mensaje += f"🏢 {oferta['empresa']}\n"
        mensaje += f"📍 {oferta['ubicacion']}\n"
        if oferta.get("salario"):
            mensaje += f"💰 {oferta['salario']}\n"
        if oferta.get("fecha"):
            mensaje += f"📅 Publicado: {oferta['fecha']}\n"
        mensaje += f"🔗 {oferta['url']}\n"
        mensaje += f"📌 Fuente: {oferta['fuente']}\n\n"

    mensaje += f"——————————————\n"
    mensaje += f"📊 <b>Resumen:</b> {madrid_count} en Madrid · {remoto_count} en remoto"

    enviar_telegram(mensaje)
    print("✅ Mensaje enviado por Telegram")

if __name__ == "__main__":
    main()