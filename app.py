import re
import tempfile

import edge_tts
import gradio as gr

# Voces neuronales de Microsoft Edge que leen ruso.
# Las "multilingües" son las más expresivas, pero pueden tener un leve acento.
VOCES = {
    "Svetlana — mujer, rusa nativa (recomendada)": "ru-RU-SvetlanaNeural",
    "Dmitry — hombre, ruso nativo (recomendada)": "ru-RU-DmitryNeural",
    "Ava — mujer, multilingüe (más expresiva)": "en-US-AvaMultilingualNeural",
    "Andrew — hombre, multilingüe (más expresivo)": "en-US-AndrewMultilingualNeural",
    "Emma — mujer, multilingüe": "en-US-EmmaMultilingualNeural",
    "Brian — hombre, multilingüe": "en-US-BrianMultilingualNeural",
}

VOCALES = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
MAX_CHARS = 30000

EJEMPLO = (
    "Здравствуйте! Это пример того, как звучит мой голос. "
    "Я могу читать статьи, книги и письма — спокойно, с паузами и естественной интонацией. "
    "Если слово читается с неправильным ударением, поставьте плюс перед ударной гласной: з+амок или зам+ок."
)


def preparar(texto: str, acentos: bool) -> str:
    texto = texto.replace("\r\n", "\n")
    texto = re.sub(r"[ \t]+", " ", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    if acentos:
        # "+а" -> "а" con tilde de acento (U+0301), que la voz usa como ударение
        texto = re.sub(rf"\+([{VOCALES}])", "\\1\u0301", texto)
    return texto.strip()


async def convertir(texto, voz, velocidad, tono, acentos):
    texto = preparar(texto or "", acentos)
    if not texto:
        raise gr.Error("Escribí o pegá un texto primero.")
    if len(texto) > MAX_CHARS:
        raise gr.Error(f"El texto es muy largo ({len(texto)} caracteres). Máximo: {MAX_CHARS}.")

    rate = f"{int(velocidad):+d}%"
    pitch = f"{int(tono):+d}Hz"
    salida = tempfile.NamedTemporaryFile(prefix="audio_ru_", suffix=".mp3", delete=False).name

    try:
        com = edge_tts.Communicate(texto, VOCES[voz], rate=rate, pitch=pitch)
        await com.save(salida)
    except Exception as e:
        raise gr.Error(f"No se pudo generar el audio: {e}. Probá de nuevo en un minuto.")
    return salida


def contar(texto):
    n = len(texto or "")
    return f"{n} / {MAX_CHARS} caracteres"


CSS = """
.gradio-container {max-width: 760px !important; margin: auto;}
#titulo h1 {margin-bottom: 0;}
"""

with gr.Blocks(title="Texto a MP3 en ruso", css=CSS, theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        "# Texto → MP3 en ruso\n"
        "Pegá tu texto, elegí una voz y descargá el MP3.",
        elem_id="titulo",
    )

    texto = gr.Textbox(
        label="Texto en ruso",
        value=EJEMPLO,
        lines=10,
        max_lines=30,
        placeholder="Вставьте сюда текст…",
    )
    contador = gr.Markdown(contar(EJEMPLO))

    voz = gr.Dropdown(choices=list(VOCES), value=list(VOCES)[0], label="Voz")
    with gr.Row():
        velocidad = gr.Slider(-50, 50, value=-5, step=5, label="Velocidad (%)")
        tono = gr.Slider(-20, 20, value=0, step=1, label="Tono (Hz)")
    acentos = gr.Checkbox(value=True, label="Usar «+» antes de una vocal para marcar el acento (з+амок)")

    boton = gr.Button("Generar MP3", variant="primary", size="lg")
    audio = gr.Audio(label="Resultado (usá ⬇ para descargar)", type="filepath", interactive=False)

    gr.Markdown(
        "**Consejos para que suene más natural**\n"
        "- Usá puntuación real: comas y puntos generan las pausas.\n"
        "- Escribí la «ё» cuando corresponda (всё, ещё): cambia la pronunciación.\n"
        "- Números y siglas suenan mejor escritos con letras.\n"
        "- Una velocidad de −5 % a −10 % suele sonar más relajada."
    )

    texto.change(contar, texto, contador)
    boton.click(convertir, [texto, voz, velocidad, tono, acentos], audio)

if __name__ == "__main__":
    demo.queue().launch()
