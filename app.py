from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu site incrível",
        mensagem="Bem vindo(a)",
        autor="Lucas",
        clima="Ensolarado",
        temperatura="26º"
    )
    
if __name__ == "__main__":
    app.run(debug=True)