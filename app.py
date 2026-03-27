import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
from database import db, LogDocShield
from mock_logic import analisar_visita_roda

app = Flask(__name__)
current_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(current_dir, 'doc_shield.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return redirect(url_for('doc_shield'))

@app.route('/doc-shield', methods=['GET'])
def doc_shield():
    return render_template('shield_form.html')

@app.route('/doc-shield/analisar', methods=['POST'])
def doc_shield_analisar():
    especialidade = request.form.get('especialidade')
    input_residente = request.form.get('input_residente')

    if not especialidade or not input_residente:
        return "Especialidade e Resumo do Caso são obrigatórios.", 400

    # Simulate logged in resident
    usuario_id = "residente_01"

    # Save input to DB
    novo_log = LogDocShield(
        usuario_id=usuario_id,
        especialidade=especialidade,
        input_residente=input_residente
    )
    db.session.add(novo_log)
    db.session.flush()

    # Call mock logic
    resultado = analisar_visita_roda(input_residente, especialidade)
    
    # Save output to DB
    novo_log.set_output(resultado)
    db.session.commit()

    return render_template('shield_result.html', log_id=novo_log.id, resultado=resultado)

@app.route('/doc-shield/feedback', methods=['POST'])
def doc_shield_feedback():
    data = request.get_json()
    log_id = data.get('log_id')
    feedback_util = data.get('feedback_util')

    if log_id is None or feedback_util is None:
        return jsonify({"status": "error", "message": "Dados incompletos"}), 400

    log_entry = db.session.get(LogDocShield, log_id)
    if not log_entry:
        return jsonify({"status": "error", "message": "Registro não encontrado"}), 404

    log_entry.feedback_util = bool(feedback_util)
    db.session.commit()

    return jsonify({"status": "success", "message": "Feedback salvo com sucesso"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
