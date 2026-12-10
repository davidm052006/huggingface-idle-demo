# Demo de Hugging Face en IDLE

Una prueba sencilla con [`sshleifer/tiny-gpt2`](https://huggingface.co/sshleifer/tiny-gpt2): el modelo completa una frase sobre un plátano. Es muy pequeño, así que el resultado suele ser disparatado.

## Preparación

Se necesita Python 3, IDLE, Tk, PyTorch y Transformers. En CachyOS o Arch Linux:

```bash
sudo pacman -S python tk
python -m venv .venv
.venv/bin/pip install torch transformers
```

## Ejecución

```bash
.venv/bin/python -m idlelib demo_huggingface.py
```

En IDLE, pulsa **F5**. Cambia el texto de la variable `frase` en `demo_huggingface.py` y vuelve a pulsar **F5** para mostrar otra continuación.

El modelo se descarga automáticamente la primera vez. El programa usa la CPU para funcionar también en equipos con tarjetas gráficas antiguas.
