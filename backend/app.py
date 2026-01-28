from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

MATERIALS_FILE = "materials.xlsx"
EXTERIOR_MATERIALS_FILE = "exterior_materials.xlsx"
INSULATION_FILE = "insulation.xlsx"


@app.route('/api/materials', methods=['GET'])
def get_materials():
    """Внутренняя отделка"""
    if not os.path.exists(MATERIALS_FILE):
        return jsonify([
            {"material_id": 1, "group": "Дерево", "name": "Дуб", "price_per_m2": 3500},
            {"material_id": 2, "group": "Дерево", "name": "Лиственница", "price_per_m2": 2800},
            {"material_id": 3, "group": "Дерево", "name": "Осина", "price_per_m2": 2200},
            {"material_id": 4, "group": "Пластик", "name": "Белый глянец", "price_per_m2": 1200},
            {"material_id": 5, "group": "Пластик", "name": "Дуб сонома", "price_per_m2": 1500},
            {"material_id": 6, "group": "Плитка", "name": "Керамическая", "price_per_m2": 1800},
            {"material_id": 7, "group": "Плитка", "name": "Мраморная", "price_per_m2": 4500},
            {"material_id": 8, "group": "Керамогранит", "name": "Матовый", "price_per_m2": 3000}
        ])

    df = pd.read_excel(MATERIALS_FILE)
    return jsonify(df.to_dict(orient='records'))


@app.route('/api/exterior-materials', methods=['GET'])
def get_exterior_materials():
    """Внешняя отделка"""
    if not os.path.exists(EXTERIOR_MATERIALS_FILE):
        return jsonify([
            {"material_id": 101, "group": "Сайдинг", "name": "Виниловый", "price_per_m2": 800},
            {"material_id": 102, "group": "Сайдинг", "name": "Металлический", "price_per_m2": 1200},
            {"material_id": 103, "group": "Фасадные панели", "name": "ЦСП", "price_per_m2": 600},
            {"material_id": 104, "group": "Фасадные панели", "name": "Алюминиевые", "price_per_m2": 2000},
            {"material_id": 105, "group": "Штукатурка", "name": "Декоративная", "price_per_m2": 900}
        ])

    df = pd.read_excel(EXTERIOR_MATERIALS_FILE)
    return jsonify(df.to_dict(orient='records'))


@app.route('/api/insulation', methods=['GET'])
def get_insulation():
    """Утепление для всех поверхностей"""
    # Если Excel с утеплением не найден, возвращаем дефолтный набор
    if not os.path.exists(INSULATION_FILE):
        return jsonify([
            {"material_id": 201, "name": "50 мм", "price_per_m2": 300},
            {"material_id": 202, "name": "100 мм", "price_per_m2": 500},
            {"material_id": 203, "name": "150 мм", "price_per_m2": 700}
        ])

    df = pd.read_excel(INSULATION_FILE)
    return jsonify(df.to_dict(orient='records'))


if __name__ == '__main__':
    app.run(debug=True)