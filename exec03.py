frase = "código limpo melhora manutenção"

# Converta a frase em uma lista de palavras, salvando o resultado em palavras.
palavras = frase.split(" ")
print(palavras)

# Reconstrua a frase substituindo os espaços por hífens, salvando em frase_hifenizada.
palavras_hifen = "_".join(palavras)
print(palavras_hifen)