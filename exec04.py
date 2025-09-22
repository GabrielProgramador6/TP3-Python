url = "https://sistema.exemplo.com/busca?termo=velho"

# Substitua a palavra "velho" por "novo" utilizando replace().
url_termo_novo = url.replace("velho", "novo")
print(url_termo_novo)

# Crie uma função que extraia o parametro termo da url criada.
# Essa função não deve depender de nenhuma biblioteca e só deve utilizar métodos padrão.
# Considere que url pode possuir pequenas variações como https://sistema.exemplo.com/busca?termo=velho&ref=param ou mesmo sistema.exemplo.com/busca?termo=velho

inicio = url.index("termo=") + len("termo=")
substr = url[inicio:]

if "&" in substr:
        fim = substr.index("&")
        substr[:fim]