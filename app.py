from flask import Flask, render_template_string, request
import language_tool_python

app = Flask(__name__)

# Inicializa o corretor gramatical
ferramenta = language_tool_python.LanguageTool('pt-BR')

# HTML com CSS embutido
TEMPLATE = """<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Corretor de Redação</title>
    <style>
        body { font-family: Arial, sans-serif; margin:0; padding:0; height:100vh;
               background: linear-gradient(to right, #00ff99, #0066ff);
               display:flex; justify-content:center; align-items:center;}
        .container { background: rgba(255,255,255,0.9); padding:30px; border-radius:20px;
                     box-shadow:0 8px 20px rgba(0,0,0,0.2); width:600px; text-align:center;}
        textarea { width:100%; height:200px; padding:10px; border-radius:10px; border:1px solid #ccc;
                   resize:none; font-size:16px; }
        button { margin-top:15px; padding:12px 25px; font-size:16px; border:none;
                 border-radius:10px; cursor:pointer; background:#0066ff; color:white;
                 font-weight:bold; transition:0.3s; }
        button:hover { background:#0044aa; }
        .resultado { margin-top:20px; padding:15px; background:#f0f8ff; border-radius:10px;
                     text-align:left; white-space:pre-wrap; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Redahat *Corretor de redação* para sala do futuro!</h2>
        <form method="POST">
            <textarea name="texto" placeholder="Digite sua redação aqui...">{{texto}}</textarea><br>
            <a>CDIMDET - 2025, Siga-nos no Github:</a>
            <href>https://github.com/Felipe057a</href>
            <button type="submit">Corrigir Redação</button>
        </form>
        {% if resultado %}
        <div class="resultado">
            <h3>Redação Corrigida:</h3>
            <p>{{resultado}}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

# Função de correção
def corrigir_texto(texto):
    matches = ferramenta.check(texto)
    return language_tool_python.utils.correct(texto, matches)

@app.route("/", methods=["GET", "POST"])
def index():
    texto = ""
    resultado = ""
    if request.method == "POST":
        texto = request.form.get("texto", "")
        resultado = corrigir_texto(texto)
    return render_template_string(TEMPLATE, texto=texto, resultado=resultado)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
