import ollama

cevap = ollama.chat(
    model="qwen3:4b",
    messages=[{"role": "user", "content": "Fotosentez nedir? Türkçe ve kısa cevap ver."}],
    think=False,
)
print(cevap.message.content)