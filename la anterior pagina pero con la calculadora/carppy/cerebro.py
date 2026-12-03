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
            expresion = pantalla_del_presente.replace('%', '/100')
            resultado = eval(expresion)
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