codigo_sensor = "MON2023-RN456-P01"
codigo_split = codigo_sensor.split("-")

inicio = codigo_split[0]
meio = codigo_split[1]
fim = codigo_split[2]

# ANO EXTRAIDO
ano = ""

if inicio.startswith("MON"):
    ano = inicio[3:]

print(ano)

# MEIO DA STR
print(meio)

# Os dois últimos caracteres da string, que define a unidade inventariada pela empresa.
print(fim[1:])