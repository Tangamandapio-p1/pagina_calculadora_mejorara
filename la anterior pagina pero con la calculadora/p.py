expresion = "-10+5-5*-5"

# 1. Separar números y operadores sin .append()
chara = []
numero_actual = ""

for caracter in expresion:
    if caracter in "0123456789.":
        numero_actual += caracter
    elif caracter in "+-" and numero_actual == "" and (chara == [] or chara[-1] in "+-*/"):
        numero_actual += caracter
    elif caracter in "+-*/":
        if numero_actual != "":
            chara += [numero_actual]
            numero_actual = ""
        chara += [caracter]


if numero_actual != "":
    chara += [numero_actual]

# 3. Multiplicación (*) y División (/)
i = 0
while i < len(chara):
    if chara[i] == "*" or chara[i] == "/":
        izq = float(chara[i - 1])
        der = float(chara[i + 1])

        if chara[i] == "*":
            res = izq * der
        else:
            res = izq / der
        chara[i - 1 : i + 2] = [str(res)]
    else:
        i += 1

# 4. Suma (+) y Resta (-)
total = float(chara[0])
i = 1
while i < len(chara):
    operador = chara[i]
    siguiente = float(chara[i + 1])

    if operador == "+":
        total += siguiente
    elif operador == "-":
        total -= siguiente
    i += 2

if total == int(total):
    resultado = str(int(total))
else:
    resultado = str(total)

print(resultado)
