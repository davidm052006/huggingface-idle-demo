"""Demo pequeña de Hugging Face para ejecutar con F5 en IDLE."""

from transformers import pipeline


frase = "Once upon a time, a banana"

print("Cargando el modelo pequeño de Hugging Face...")
inventor = pipeline(
    "text-generation",
    model="sshleifer/tiny-gpt2",
    device="cpu",  # La GPU de este equipo no es compatible con el PyTorch instalado.
)

resultado = inventor(
    frase,
    max_new_tokens=25,
    do_sample=True,
    pad_token_id=50256,
)

print("\nFrase inicial:", frase)
print("Continuación inventada:", resultado[0]["generated_text"])
