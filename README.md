---
title: Texto a MP3 en ruso
emoji: 🎙️
colorFrom: red
colorTo: blue
sdk: gradio
sdk_version: 5.9.1
app_file: app.py
pinned: false
---

# Texto → MP3 en ruso

App web que convierte texto en ruso a MP3 con voces neuronales de Microsoft Edge
(Svetlana y Dmitry, nativas, y cuatro voces multilingües más expresivas).

- Control de velocidad y tono.
- Acento manual: escribí `+` antes de la vocal tónica (`з+амок`, `зам+ок`).
- Textos de hasta 30.000 caracteres.

## Versión en el navegador (GitHub Pages)

<https://luisfader.github.io/ruso/>: voces Piper que corren en tu navegador, sin servidor.
El código está en `docs/index.html`.

## Versión con voces de Microsoft (Hugging Face Spaces)

Suena más natural, pero necesita un servidor Python, así que va en Hugging Face Spaces.
Este repo se sincroniza solo:

1. Creá un Space en <https://huggingface.co/new-space> con SDK **Gradio** (por ejemplo `luisfader/ruso`).
2. Creá un token de escritura en <https://huggingface.co/settings/tokens>.
3. En este repo de GitHub: **Settings → Secrets and variables → Actions**
   - Secret `HF_TOKEN` = el token.
   - Variable `HF_SPACE` = el nombre del Space (`usuario/nombre`).
4. Cada push a `main` (o **Actions → Sync to Hugging Face → Run workflow**) actualiza el Space.

## Correrla en tu compu

```bash
pip install gradio edge-tts
python app.py
```

Nota: usa el servicio de lectura en voz alta de Edge, que no es una API oficial y podría cambiar.
