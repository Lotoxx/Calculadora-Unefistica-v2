from pyscript import document, window
from pyodide.ffi import create_proxy

proxies_activos = []

for digito in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
    boton_num = document.querySelector(f"#btn-{digito}")

    def al_pulsar_digito(event, d=digito):
        guasacaca = window.obtenerCasillaActiva()
        if guasacaca is None:
            guasacaca = document.querySelector("#num1")
        valor = guasacaca.value or ""
        guasacaca.value = valor + d
        guasacaca.focus()

    proxy_num = create_proxy(al_pulsar_digito)
    proxies_activos.append(proxy_num)
    boton_num.addEventListener("click", proxy_num)

def al_pulsar_punto(event):
    guasacaca = window.obtenerCasillaActiva()
    if guasacaca is None:
        guasacaca = document.querySelector("#num1")
    valor = guasacaca.value or ""
    if "." not in valor:
        guasacaca.value = valor + "."
        guasacaca.focus()

proxy_punto = create_proxy(al_pulsar_punto)
proxies_activos.append(proxy_punto)
document.querySelector("#btn-punto").addEventListener("click", proxy_punto)

def al_borrar_uno(event):
    guasacaca = window.obtenerCasillaActiva()
    if guasacaca is None:
        guasacaca = document.querySelector("#num1")
    valor = guasacaca.value or ""
    guasacaca.value = valor[:-1]
    guasacaca.focus()

proxy_borrar = create_proxy(al_borrar_uno)
proxies_activos.append(proxy_borrar)
document.querySelector("#btn-borrar").addEventListener("click", proxy_borrar)

def al_limpiar(event):
    document.querySelector("#num1").value = ""
    document.querySelector("#num2").value = ""
    document.querySelector("#resultado").innerText = "0"

proxy_limpiar = create_proxy(al_limpiar)
proxies_activos.append(proxy_limpiar)
document.querySelector("#btn-limpiar").addEventListener("click", proxy_limpiar)

for simbolo, op in [("suma", "+"), ("resta", "-"), ("mult", "*"), ("div", "/")]:
    boton_op = document.querySelector(f"#btn-{simbolo}")

    def al_operar(event, operador=op):
        texto_num1 = document.querySelector("#num1").value
        texto_num2 = document.querySelector("#num2").value

        if texto_num1 == "" or texto_num2 == "":
            resultado_final = "Por favor ingrese ambos números"
        else:
            n1 = float(texto_num1)
            n2 = float(texto_num2)

            if operador == "+":
                calculo = n1 + n2
            elif operador == "-":
                calculo = n1 - n2
            elif operador == "*":
                calculo = n1 * n2
            elif operador == "/":
                if n2 == 0:
                    document.querySelector("#resultado").innerText = "Error: PROHIBIDO dividir por cero, animal >:u"
                    return
                calculo = n1 / n2

            if isinstance(calculo, float) and calculo.is_integer():
                resultado_final = int(calculo)
            else:
                resultado_final = round(calculo, 8) if isinstance(calculo, float) else calculo

        document.querySelector("#resultado").innerText = str(resultado_final)

    proxy_op = create_proxy(al_operar)
    proxies_activos.append(proxy_op)
    boton_op.addEventListener("click", proxy_op)