from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        try:
            edad = int(request.form.get("edad", "0"))
            cantidad = int(request.form.get("cantidad", "0"))
        except ValueError:
            return render_template(
                "ejercicio1.html",
                error="Por favor, ingresa una edad y una cantidad válidas."
            )

        if not nombre or edad < 0 or cantidad <= 0:
            return render_template(
                "ejercicio1.html",
                error="Completa el nombre y utiliza valores válidos (cantidad mayor que cero)."
            )

        precio_unitario = 9000
        total_sin_descuento = cantidad * precio_unitario

        if 18 <= edad <= 30:
            porcentaje_descuento = 15
        elif edad > 30:
            porcentaje_descuento = 25
        else:
            porcentaje_descuento = 0

        descuento = total_sin_descuento * porcentaje_descuento / 100
        total_pagar = total_sin_descuento - descuento

        resultado = {
            "nombre": nombre,
            "cantidad": cantidad,
            "total_sin_descuento": total_sin_descuento,
            "porcentaje_descuento": porcentaje_descuento,
            "descuento": descuento,
            "total_pagar": total_pagar
        }
        return render_template("resultado_compra.html", resultado=resultado)

    return render_template("ejercicio1.html")


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    correcto = False

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        clave = request.form.get("clave", "")

        usuarios = {
            "juan": {"clave": "admin", "tipo": "administrador"},
            "pepe": {"clave": "user", "tipo": "usuario"}
        }

        if usuario in usuarios and usuarios[usuario]["clave"] == clave:
            mensaje = f"Bienvenido {usuarios[usuario]['tipo']} {usuario}"
            correcto = True
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje, correcto=correcto)


if __name__ == "__main__":
    app.run(debug=True)
