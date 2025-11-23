from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        n1 = float(request.form["nota1"])
        n2 = float(request.form["nota2"])
        n3 = float(request.form["nota3"])
        asistencia = float(request.form["asistencia"])

        promedio = round((n1 + n2 + n3) / 3, 2)

        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        return render_template("ejercicio1_resultado.html",
                               promedio=promedio,
                               estado=estado,
                               asistencia=asistencia)

    return render_template("ejercicio1.html")


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nombre1 = request.form["nombre1"]
        nombre2 = request.form["nombre2"]
        nombre3 = request.form["nombre3"]

        lista = [nombre1, nombre2, nombre3]
        mayor = max(lista, key=len)
        cantidad = len(mayor)

        return render_template("ejercicio2_resultado.html",
                               mayor=mayor,
                               cantidad=cantidad)

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)