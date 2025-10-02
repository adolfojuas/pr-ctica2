# backend/api.py
from flask import Flask, request, jsonify
import algoritmos as alg
from sympy import SympifyError

app = Flask(__name__)


# Verficación de datos

def is_number(x):
    return isinstance(x, (int, float))

def validate_matrix(data):
    """Valida que data sea una matriz cuadrada de tamaño entre 2 y 5 y solo contenga números."""
    if data is None:
        return False, "Falta la matriz"
    if not isinstance(data, list):
        return False, "La matriz debe ser una lista de listas"
    n = len(data)
    if n < 2 or n > 5:
        return False, "La matriz debe ser de tamaño entre 2x2 y 5x5"
    for fila in data:
        if not isinstance(fila, list) or len(fila) != n:
            return False, "La matriz debe ser cuadrada"
        for val in fila:
            if not is_number(val):
                return False, "La matriz solo puede contener números (int/float)"
    return True, None


#  Determinante

@app.route('/determinante', methods=['POST'])
def endpoint_determinante():
    data = request.get_json()
    matriz = data.get("matriz") if data else None

    ok, err = validate_matrix(matriz)
    if not ok:
        return jsonify({"error": err}), 400

    try:
        det = alg.determinante(matriz)
        return jsonify({"determinante": det})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

 
# Autovalores

@app.route('/autovalores', methods=['POST'])
def endpoint_autovalores():
    data = request.get_json()
    matriz = data.get("matriz") if data else None

    ok, err = validate_matrix(matriz)
    if not ok:
        return jsonify({"error": err}), 400

    try:
        valores = alg.autovalores(matriz)
        return jsonify({"autovalores": [str(v) for v in valores]})
    except SympifyError as e:
        return jsonify({"error": "Error simbólico: " + str(e)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Unión de conjuntos

@app.route('/union', methods=['POST'])
def endpoint_union():
    data = request.get_json()
    A = data.get("A") if data else None
    B = data.get("B") if data else None
    if not isinstance(A, list) or not isinstance(B, list):
        return jsonify({"error": "A y B deben ser listas"}), 400
    if not all(isinstance(x, (int, float, str)) for x in (A + B)):
        return jsonify({"error": "Los conjuntos solo pueden contener números o cadenas"}), 400
    return jsonify({"union": alg.union_conjuntos(A, B)})


# Intersección de conjuntos

@app.route('/interseccion', methods=['POST'])
def endpoint_interseccion():
    data = request.get_json()
    A = data.get("A") if data else None
    B = data.get("B") if data else None
    if not isinstance(A, list) or not isinstance(B, list):
        return jsonify({"error": "A y B deben ser listas"}), 400
    if not all(isinstance(x, (int, float, str)) for x in (A + B)):
        return jsonify({"error": "Los conjuntos solo pueden contener números o cadenas"}), 400
    return jsonify({"interseccion": alg.interseccion_conjuntos(A, B)})


# MCD

@app.route('/mcd', methods=['POST'])
def endpoint_mcd():
    data = request.get_json()
    a = data.get("a") if data else None
    b = data.get("b") if data else None
    if not isinstance(a, int) or not isinstance(b, int):
        return jsonify({"error": "a y b deben ser enteros"}), 400
    try:
        return jsonify({"mcd": alg.mcd(a, b)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# MCM

@app.route('/mcm', methods=['POST'])
def endpoint_mcm():
    data = request.get_json()
    a = data.get("a") if data else None
    b = data.get("b") if data else None
    if not isinstance(a, int) or not isinstance(b, int):
        return jsonify({"error": "a y b deben ser enteros"}), 400
    try:
        return jsonify({"mcm": alg.mcm(a, b)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Múltiplo de 9

@app.route('/multiplo9', methods=['POST'])
def endpoint_multiplo9():
    data = request.get_json()
    n = data.get("n") if data else None
    if not isinstance(n, int):
        return jsonify({"error": "n debe ser un entero"}), 400
    try:
        return jsonify({"es_multiplo_9": alg.multiplo_9(n)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Múltiplo de 7

@app.route('/multiplo7', methods=['POST'])
def endpoint_multiplo7():
    data = request.get_json()
    n = data.get("n") if data else None
    if not isinstance(n, int):
        return jsonify({"error": "n debe ser un entero"}), 400
    try:
        return jsonify({"es_multiplo_7": alg.multiplo_7(n)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Múltiplo de 11

@app.route('/multiplo11', methods=['POST'])
def endpoint_multiplo11():
    data = request.get_json()
    n = data.get("n") if data else None
    if not isinstance(n, int):
        return jsonify({"error": "n debe ser un entero"}), 400
    try:
        return jsonify({"es_multiplo_11": alg.multiplo_11(n)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Múltiplo de 17

@app.route('/multiplo17', methods=['POST'])
def endpoint_multiplo17():
    data = request.get_json()
    n = data.get("n") if data else None
    if not isinstance(n, int):
        return jsonify({"error": "n debe ser un entero"}), 400
    try:
        return jsonify({"es_multiplo_17": alg.multiplo_17(n)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
