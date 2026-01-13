from flask import Flask, render_template, request
import random

def get_response():
    pool = [
        "Tout à fait.",
        "Oula...",
        "Mais qu'est-ce que tu racontes encore toi...",
        "T'es vraiment irrécupérable.'",
        "Je t'en poses moi des questions ?",
        "Heu pardon je n'étais pas attentif, tu peux répéter ?",
        "Redemande plus tard.",
        "Je ne suis pas sûr.",
        "N’insiste pas.",
        "Les astres hésitent… comme toi...",
        "C'est ridicule...",
        "Le destin est de mauvaise humeur.",
        "C’est compliqué…",
        "Même moi je ne sais pas.",
        "C'en est assez.",
        "Erreur 404 : réponse non trouvée",
    ]
    return random.choice(pool)

app = Flask("BouleMagique")

@app.route("/", methods=["GET", "POST"])
def index():
    response = None
    question = None
    if request.method == "POST":
        response = get_response()
        question = request.form.get("question")
    return render_template("index.html", response=response, question=question)

app.run("0.0.0.0", 3904, debug=True)