"""Lección 3 — Haciendo una solicitud (versión script del notebook).

Correr desde la raíz de la carpeta:
    uv run python lecciones/03_primera_solicitud.py
"""

from dotenv import load_dotenv

load_dotenv()  # lee ANTHROPIC_API_KEY del archivo .env

from anthropic import Anthropic

client = Anthropic()
model = "claude-haiku-4-5"  # el modelo que fija el curso

message = client.messages.create(
    model=model,
    max_tokens=1000,  # tope de seguridad, no un objetivo
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence",
        }
    ],
)

# El objeto completo trae metadatos (id, usage, stop_reason...)
print("stop_reason:", message.stop_reason)
print("tokens:", message.usage.input_tokens, "entrada /", message.usage.output_tokens, "salida")
print()
# Lo que normalmente interesa: el texto
print(message.content[0].text)
