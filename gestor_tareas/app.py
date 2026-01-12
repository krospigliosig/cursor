from flask import Flask, request, redirect, render_template

tareas = []

siguiente_id = 1

def agregar_tarea(texto):
    global siguiente_id
    tareas.append({'id': siguiente_id, 'texto': texto, 'hecho': False})
    siguiente_id += 1

def completar_tarea(id):
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['hecho'] = True
            break

app = Flask(__name__)

# Planificación de rutas para app to-do list:
# 1. Ruta raíz: /
# 2. Ruta para agregar una tarea (POST): /agregar
# 3. Ruta para completar una tarea: /completar/<id>
# 3.1. Cada tarea puede ser un dict con {'id': ..., 'texto': ..., 'hecho': ...}

@app.route('/')
def index():
    # Ordenar tareas: incompletas primero, luego ordenadas
    tareas_ordenadas = sorted(tareas, key=lambda t: t['hecho'])
    return render_template('index.html', tareas=tareas_ordenadas)

@app.route('/agregar', methods=['POST'])
def agregar():
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect('/')

@app.route('/completar/<int:id>')
def completar(id):
    completar_tarea(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)