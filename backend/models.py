from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()


class UserProject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(100), nullable=False, unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Данные проекта
    length = db.Column(db.Float, default=3.0)
    width = db.Column(db.Float, default=1.2)
    height = db.Column(db.Float, default=2.5)

    # Отделка: JSON строка
    surface_materials = db.Column(db.Text, default='{}')
    openings_data = db.Column(db.Text, default='{}')

    def to_dict(self):
        return {
            'id': self.id,
            'session_id': self.session_id,
            'length': self.length,
            'width': self.width,
            'height': self.height,
            'surface_materials': json.loads(self.surface_materials),
            'openings_data': json.loads(self.openings_data)
        }

    def from_dict(self, data):
        self.length = data.get('length', 3.0)
        self.width = data.get('width', 1.2)
        self.height = data.get('height', 2.5)
        self.surface_materials = json.dumps(data.get('surface_materials', {}))
        self.openings_data = json.dumps(data.get('openings_data', {}))