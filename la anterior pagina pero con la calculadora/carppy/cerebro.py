from flask import Flask, render_template, request

delta = Flask(__name__, template_folder='../carphtml', static_folder='..', static_url_path='/static')

@delta.route('/')
def inicio():
    return render_template('cuerpocal.html', salida_de_numeros="0")

@delta.route('/calcular', methods=['POST'])
def calcular():
    pantalla_del_presente = request.form.get('pantalla', '0')
    boton_activador = request.form.get('boton')
# boton activador es el boton que se presiono
    if boton_activador == 'AC':
        nuevo_dato = "0"
    elif boton_activador == 'DEL':
        if len(pantalla_del_presente) > 1 and pantalla_del_presente != "Error":
            nuevo_dato = pantalla_del_presente[:-1]
        else:
            nuevo_dato = "0"

    elif boton_activador == '=':
        try:
            dato_corregido = ""
            for letra in pantalla_del_presente:
                if letra == '%':
                    dato_corregido += '/100'
                else:
                    dato_corregido += letra
            expresion = dato_corregido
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
            # Validar que no empiece ni termine con operador (ej: "/100" o "5*")
            if chara == [] or chara[0] in "+-*/" or chara[-1] in "+-*/":
                nuevo_dato = "Error"
            else:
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
                nuevo_dato = str(resultado)
        except Exception:
            nuevo_dato = "Error"

    else:
        if pantalla_del_presente == "0" or pantalla_del_presente == "Error":
            nuevo_dato = boton_activador
        else:
            nuevo_dato = pantalla_del_presente + boton_activador

    return render_template('cuerpocal.html', salida_de_numeros=nuevo_dato)

if __name__ == '__main__':
    delta.run(debug=True)