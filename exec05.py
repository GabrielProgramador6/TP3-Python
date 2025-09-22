nome_arquivo = "relat_2024_final_v2.csv"

# Verifique se ela começa com "relat_" usando startswith().
if nome_arquivo.startswith("relat_"):
    print(nome_arquivo.split("_")[0])

# Verifique se ela contém a palavra "final" com find().
index = nome_arquivo.find("final")
substr = nome_arquivo[index:]

if "_" in substr:
    fim = substr.index("_")
    substr = substr[:fim]

print(substr)

# Faça uma função que retorne a versão que a base de dados se encontra.
def versao():
    v = nome_arquivo.split("_").pop()

    if "." in v:
        v_fim = v.index(".")
        v_substr = v[:v_fim]

    print(v_substr)

versao()