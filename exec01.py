codigo = "B12-8391-L5"

# RETORNA B, POIS B É O PRIMEIRO CARACTER
print(codigo[0])

# RETORNA 8
codigo_split = codigo.split("-")
print(codigo_split[1][0])

# RETORNA O ULTIMO CARACTER
ultimo_caracter_codigo = codigo_split[2][-1]
print(ultimo_caracter_codigo)