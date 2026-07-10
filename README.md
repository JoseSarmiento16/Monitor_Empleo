# 🤖 Monitor Empleo IT

**Bot de Telegram que busca y filtra automáticamente ofertas de empleo IT junior — enviando un resumen diario personalizado.**

Desarrollado en Python para automatizar la búsqueda de empleo en el sector tecnológico.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![Telegram](https://img.shields.io/badge/Telegram-Bot%20API-26A5E4?style=for-the-badge&logo=telegram)](https://core.telegram.org/bots)
[![Estado](https://img.shields.io/badge/Estado-Activo-success?style=for-the-badge)]()

---

## 💡 ¿Por qué existe este proyecto?

Buscar empleo IT como junior en España implica revisar múltiples portales cada día, filtrar ofertas irrelevantes y lidiar con anuncios duplicados o desactualizados.

**Monitor Empleo automatiza todo ese proceso** — cada mañana recibes directamente en Telegram un resumen limpio con las ofertas más recientes y relevantes para tu perfil, sin repeticiones y sin ruido.

---

## 🚀 ¿Qué hace?

- 🔍 **Busca ofertas IT junior** en Madrid y en remoto cada día de forma automática
- 🏷️ **Filtra por tecnologías relevantes** — Python · Flutter · Java · JavaScript · y más
- 🗑️ **Elimina ofertas antiguas** de más de 30 días
- ✅ **Evita duplicados** gracias a un histórico local entre ejecuciones
- 📬 **Envía resumen diario por Telegram** con título, empresa, ubicación, salario y fecha

---

## 🛠️ Stack tecnológico

| Tecnología | Uso |
|---|---|
| Python 3.12 | Lenguaje principal |
| Telegram Bot API | Envío de notificaciones en tiempo real |
| Adzuna API | Búsqueda de ofertas de empleo |
| Jooble API | Agregador de ofertas en España |
| python-dotenv | Gestión segura de credenciales |

---

## 📁 Estructura del proyecto

```
Monitor_Empleo/
├── MONITOR_EMPLEO.PY   # Script principal — lógica de búsqueda y filtrado
├── config.py           # Carga de variables de entorno
├── .env                # Credenciales (NO incluido en GitHub)
├── .gitignore          # Archivos excluidos del repositorio
└── README.md           # Documentación del proyecto
```

---

## ⚙️ Instalación y uso

```bash
# 1. Clona el repositorio
git clone https://github.com/JoseSarmiento16/Monitor_Empleo.git
cd Monitor_Empleo

# 2. Instala las dependencias
pip install requests python-dotenv

# 3. Crea tu archivo .env con tus credenciales
```

Contenido del archivo `.env`:
```env
TOKEN=tu_token_telegram
CHAT_ID=tu_chat_id
ADZUNA_APP_ID=tu_app_id
ADZUNA_API_KEY=tu_api_key
JOOBLE_API_KEY=tu_clave_jooble
```

```bash
# 4. Ejecuta el bot
python MONITOR_EMPLEO.PY
```

> 💡 Para automatizar la ejecución diaria puedes usar **cron** en Linux/Mac o el **Programador de tareas** en Windows.

---

## 🔮 Roadmap

Mejoras planificadas:

- [ ] Filtrado por rango de salario
- [ ] Soporte para más portales de empleo (InfoJobs, LinkedIn Jobs)
- [ ] Panel web para configurar filtros sin tocar el código
- [ ] Notificaciones de nuevas ofertas en tiempo real (no solo diarias)
- [ ] Sistema de puntuación de ofertas por relevancia

---

## 👨‍💻 Autor

**José Antonio Sarmiento Mencias**

Técnico Superior en Desarrollo de Aplicaciones Multiplataforma (DAM)
CESUR Plaza Elíptica · Madrid

[![LinkedIn](https://img.shields.io/badge/LinkedIn-josesarmiento16-0077B5?style=flat&logo=linkedin)](https://linkedin.com/in/josesarmiento16)
[![GitHub](https://img.shields.io/badge/GitHub-JoseSarmiento16-181717?style=flat&logo=github)](https://github.com/JoseSarmiento16)

---

*Proyecto personal de automatización — Python · Telegram Bot API · Adzuna · Jooble*