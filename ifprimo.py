valor = []
valor_primos = []
for i in range (1,10000):
    valor.append(i + 1)
for numero_inicial in range (2, len(valor) + 2):
    primo = True
    for i in range (2, numero_inicial):
        if numero_inicial % i == 0:
            primo = False
            break
    if primo:
        valor_primos.append(numero_inicial)
print(valor_primos)
        