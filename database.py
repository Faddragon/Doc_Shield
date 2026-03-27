from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class LogDocShield(db.Model):
    __tablename__ = 'log_doc_shield'

    id = db.Column(db.Integer, primary_key=True)
    data_hora = db.Column(db.DateTime, default=datetime.utcnow)
    usuario_id = db.Column(db.String(50), nullable=False)
    especialidade = db.Column(db.String(100), nullable=False)
    input_residente = db.Column(db.Text, nullable=False)
    output_gerado = db.Column(db.Text, nullable=True) # Storing JSON as Text
    feedback_util = db.Column(db.Boolean, nullable=True)

    def set_output(self, dict_data):
        self.output_gerado = json.dumps(dict_data)

    def get_output(self):
        if self.output_gerado:
            return json.loads(self.output_gerado)
        return None
