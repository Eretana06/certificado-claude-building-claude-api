<div align="center">

# 🤖 Certificado · Building with the Claude API

**Mi práctica del curso _Desarrollando con la Claude API_ de Anthropic Academy**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Anthropic SDK](https://img.shields.io/badge/anthropic-%3C1-D97757)
![Modelo](https://img.shields.io/badge/modelo-claude--haiku--4--5-CC785C)
![Jupyter](https://img.shields.io/badge/Jupyter-Lab-F37626?logo=jupyter&logoColor=white)
![uv](https://img.shields.io/badge/deps-uv-DE5FE9)

</div>

---

## 📈 Progreso

| # | Lección | Estado | Notebook |
|:-:|---|:-:|---|
| 1 | Introducción | ✅ | — |
| 2 | Obtener una clave de API | ✅ | — |
| 3 | Haciendo una solicitud | ✅ | [`03_primera_solicitud.ipynb`](lecciones/03_primera_solicitud.ipynb) · [`.py`](lecciones/03_primera_solicitud.py) |
| 4 | Conversaciones de múltiples turnos | 🚧 | [`001_requests.ipynb`](lecciones/001_requests.ipynb) |

## 🧠 Lo que voy aprendiendo

### Lección 3 · Haciendo una solicitud
- `client.messages.create()` necesita tres cosas: **`model`**, **`max_tokens`** y **`messages`**.
- `max_tokens` es un **tope de seguridad**, no un objetivo: Claude escribe lo que necesita y solo se corta si llega al límite (`stop_reason == "max_tokens"`).
- Cada mensaje es un diccionario con `role` (`"user"` o `"assistant"`, nada más) y `content`.
- El texto de la respuesta está en `message.content[0].text`; el resto del objeto trae metadatos como `usage` y `stop_reason`.

### Lección 4 · Conversaciones de múltiples turnos
- La API **no guarda memoria**: cada llamada es independiente.
- Para conversar hay que mandar el historial completo cada vez, alternando `user` y `assistant`.
- Funciones de apoyo: `add_user_message()`, `add_assistant_message()` y `chat()`.

## 🗂️ Estructura

```
certificado-claude-building-claude-api/
├── lecciones/          # un notebook por lección
├── .env.example        # plantilla de la clave (el .env real no se sube)
├── pyproject.toml      # dependencias, manejadas con uv
└── uv.lock
```

## 🚀 Cómo correrlo

```bash
git clone <este-repo> && cd certificado-claude-building-claude-api
cp .env.example .env          # pegar la clave en ANTHROPIC_API_KEY
uv sync                       # instala Python 3.12 y las dependencias
uv run jupyter lab            # abrir lecciones/*.ipynb
```

> [!IMPORTANT]
> El curso fija **`claude-haiku-4-5`** y **`anthropic<1`**. No actualizar el paquete: las versiones nuevas rompen las lecciones de `temperature` y de mensajes prerellenados.

> [!TIP]
> El entorno lo maneja **uv**, así que `%pip install` no funciona dentro del notebook. Para agregar un paquete: `uv add <paquete>` y reiniciar el kernel.

## 🐞 Errores que me encontré

| Error | Causa | Arreglo |
|---|---|---|
| `Could not resolve authentication method` | La línea de la clave en `.env` estaba comentada con `#` | Quitar el `#` |
| `No module named pip` | `%pip install` en un entorno de uv | Saltar la celda: los paquetes ya están instalados |
| `BadRequestError` (400) | `"role": "users"` | Usar `"user"` en singular |
| La celda no muestra nada | Termina en una asignación (`x = chat(...)`) | Poner la variable sola en la última línea |

---

<div align="center"><sub>Hecho practicando con Claude · Anthropic Academy</sub></div>
