from flask import Flask, render_template
from database import database
from controllers.chamados_routes import chamados_bp

app = Flask(__name__)

# Configuração de Blueprints
app.register_blueprint(chamados_bp)

# Rota para a Interface Web
@app.route("/")
def index():
    return render_template("index.html")

if __name__ == '__main__':
    # Inicializa as tabelas do banco de dados
    database.init_database()
    
    print("-" * 30)
    print("HELPDESK PRO INICIADO")
    print("Acesse: http://127.0.0.1:5000")
    print("-" * 30)
    
    app.run(debug=True, port=5000)