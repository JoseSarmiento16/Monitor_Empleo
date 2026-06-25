# 🤖 Empleo IT — Bot de Ofertas de Empleo Junior

Bot de Telegram que busca y filtra automáticamente ofertas de empleo IT para perfiles junior, enviando un resumen diario personalizado.

## 🚀 ¿Qué hace?

- Busca ofertas de empleo IT junior en **Madrid** y **remoto** cada día
- Filtra por tecnologías relevantes (Python, Flutter, Java, JavaScript, etc.)
- Elimina ofertas antiguas (más de 30 días)
- Evita duplicados entre días gracias a un historial local
- Envía un resumen diario por **Telegram** con título, empresa, ubicación, salario y fecha

## 🛠️ Tecnologías utilizadas

- **Python 3.12**
- **Telegram Bot API** — notificaciones en tiempo real
- **Adzuna API** — búsqueda de ofertas de empleo
- **Jooble API** — agregador de ofertas en España
- **python-dotenv** — gestión segura de credenciales

## 📋 Estructura del proyecto
monitor_empleo/
├── MONITOR_EMPLEO.PY   # Script principal
├── config.py           # Carga de variables de entorno
├── .env                # Credenciales (no incluido en GitHub)
├── .gitignore          # Archivos excluidos de GitHub
└── README.md           # Documentación del proyecto
## ⚙️ Instalación

1. Clona el repositorio:
git clone https://github.com/JoseSarmiento16/monitor_empleo.git
2. Instala las dependencias:
pip install requests python-dotenv

3. Crea un archivo `.env` con tus credenciales:
TOKEN=tu_token_telegram
CHAT_ID=tu_chat_id
ADZUNA_APP_ID=tu_app_id
ADZUNA_API_KEY=tu_api_key
JOOBLE_API_KEY=tu_clave_jooble

4. Ejecuta el script:
python MONITOR_EMPLEO.PY

## 👨‍💻 Autor

**Jose Sarmiento** — Estudiante de DAM (Desarrollo de Aplicaciones Multiplataforma)

[![GitHub](https://img.shields.io/badge/GitHub-JoseSarmiento16-black?logo=github)](https://github.com/JoseSarmiento16)