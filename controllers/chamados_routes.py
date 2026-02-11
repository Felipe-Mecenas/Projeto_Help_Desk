from flask import Blueprint, request, jsonify
from database import database
import sqlite3

chamados_bp = Blueprint("chamados", __name__)

# Contador de rodízio global
ultimo_tecnico_idx = 0

@chamados_bp.route("/chamados", methods=["POST"])
def criar_chamado():
    global ultimo_tecnico_idx
    dados = request.json
    
    if not dados or 'titulo' not in dados:
        return jsonify({"erro": "Título é obrigatório"}), 400

    try:
        with database.get_connection() as conn:
            cursor = conn.cursor()
            
            # 1. Pega os técnicos para o rodízio
            cursor.execute("SELECT id FROM tecnicos ORDER BY id ASC")
            tecnicos = cursor.fetchall()
            
            if not tecnicos:
                return jsonify({"erro": "Nenhum técnico cadastrado"}), 500
            
            # 2. Define o técnico da vez
            tecnico_id = tecnicos[ultimo_tecnico_idx]['id']
            ultimo_tecnico_idx = (ultimo_tecnico_idx + 1) % len(tecnicos)
            
            # 3. Insere o chamado
            cursor.execute("""
                INSERT INTO chamados (titulo, descricao, prioridade, tecnico_id, status) 
                VALUES (?, ?, ?, ?, 'Aberto')
            """, (dados['titulo'], dados.get('descricao', ''), dados.get('prioridade', 'Baixa'), tecnico_id))
            conn.commit()
            
        return jsonify({"mensagem": "Criado com sucesso"}), 201
    except sqlite3.OperationalError:
        return jsonify({"erro": "Banco ocupado, tente novamente"}), 503
    except Exception as e:
        return jsonify({"erro": str(e)}), 400

@chamados_bp.route("/chamados", methods=["GET"])
def listar_todos():
    try:
        with database.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT c.*, t.nome as tecnico_nome 
                FROM chamados c 
                LEFT JOIN tecnicos t ON c.tecnico_id = t.id
                ORDER BY c.id DESC
            """)
            registros = cursor.fetchall()
            return jsonify([dict(ix) for ix in registros])
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

# Rota para o botão amarelo (Registrar)
@chamados_bp.route("/registrar/<int:id>", methods=["PATCH"])
def registrar_chamado(id):
    with database.get_connection() as conn:
        conn.execute("UPDATE chamados SET status = 'Registrado' WHERE id = ?", (id,))
        conn.commit()
    return jsonify({"status": "ok"})

# Rota para o botão vermelho (Deletar)
@chamados_bp.route("/chamados/<int:id>", methods=["DELETE"])
def deletar_chamado(id):
    with database.get_connection() as conn:
        conn.execute("DELETE FROM chamados WHERE id = ?", (id,))
        conn.commit()
    return jsonify({"status": "ok"})