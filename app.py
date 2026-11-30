import math
import re
from flask import Flask, render_template, request, redirect, url_for, flash, abort
import db

app = Flask(__name__)
app.secret_key = 'clave_secreta_inf133_umsa'

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404

@app.route('/')
def index():
    return redirect(url_for('listar_carreras'))

@app.route('/carreras', methods=['GET'])
def listar_carreras():
    carreras = db.obtener_carreras()
    return render_template('carreras/lista.html', carreras=carreras)

@app.route('/carreras/nueva', methods=['GET', 'POST'])
def crear_carrera():
    carrera = {'nombre': '', 'descripcion': ''}
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        carrera = {'nombre': nombre, 'descripcion': descripcion}

        if not nombre:
            flash('El nombre de la carrera es obligatorio.', 'danger')
        elif len(nombre) > 100:
            flash('El nombre no puede superar los 100 caracteres.', 'danger')
        elif len(descripcion) > 255:
            flash('La descripción no puede superar los 255 caracteres.', 'danger')
        elif db.existe_nombre_carrera(nombre):
            flash('Ya existe una carrera registrada con ese nombre.', 'danger')
        else:
            try:
                db.insertar_carrera(nombre, descripcion)
                flash('Carrera creada exitosamente.', 'success')
                return redirect(url_for('listar_carreras'))
            except Exception as e:
                flash(f'Error al guardar la carrera: {e}', 'danger')

    return render_template('carreras/form.html', carrera=carrera, accion='Nueva')

@app.route('/carreras/<int:id>', methods=['GET'])
def detalle_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)
    estudiantes = db.obtener_estudiantes_de_carrera(id)
    return render_template('carreras/detalle.html', carrera=carrera, estudiantes=estudiantes)

@app.route('/carreras/<int:id>/editar', methods=['GET', 'POST'])
def editar_carrera(id):
    carrera_db = db.obtener_carrera_por_id(id)
    if not carrera_db:
        abort(404)

    carrera = dict(carrera_db)
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        carrera['nombre'] = nombre
        carrera['descripcion'] = descripcion

        if not nombre:
            flash('El nombre de la carrera es obligatorio.', 'danger')
        elif len(nombre) > 100:
            flash('El nombre no puede superar los 100 caracteres.', 'danger')
        elif len(descripcion) > 255:
            flash('La descripción no puede superar los 255 caracteres.', 'danger')
        elif db.existe_nombre_carrera(nombre, excluir_id=id):
            flash('Ya existe otra carrera con ese nombre.', 'danger')
        else:
            try:
                db.actualizar_carrera(id, nombre, descripcion)
                flash('Carrera actualizada exitosamente.', 'success')
                return redirect(url_for('listar_carreras'))
            except Exception as e:
                flash(f'Error al actualizar la carrera: {e}', 'danger')

    return render_template('carreras/form.html', carrera=carrera, accion='Editar')

@app.route('/carreras/<int:id>/eliminar', methods=['POST'])
def eliminar_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    total_estudiantes = db.contar_estudiantes_por_carrera(id)
    if total_estudiantes > 0:
        flash(f'No se puede eliminar la carrera "{carrera["nombre"]}" porque tiene {total_estudiantes} estudiante(s) asignado(s).', 'warning')
    else:
        try:
            db.borrar_carrera(id)
            flash('Carrera eliminada exitosamente.', 'success')
        except Exception as e:
            flash(f'Error al eliminar la carrera: {e}', 'danger')

    return redirect(url_for('listar_carreras'))

@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    busqueda = request.args.get('q', '').strip()
    carrera_id = request.args.get('carrera_id', type=int)
    pagina = request.args.get('page', 1, type=int)
    if pagina < 1:
        pagina = 1

    por_pagina = 5
    estudiantes, total_registros = db.obtener_estudiantes_paginados(
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        por_pagina=por_pagina
    )
    total_paginas = math.ceil(total_registros / por_pagina) if total_registros > 0 else 1
    carreras = db.obtener_carreras()

    return render_template(
        'estudiantes/lista.html',
        estudiantes=estudiantes,
        carreras=carreras,
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        total_paginas=total_paginas,
        total_registros=total_registros
    )

@app.route('/estudiantes/nuevo', methods=['GET', 'POST'])
def crear_estudiante():
    carreras = db.obtener_carreras()
    estudiante = {'nombre': '', 'apellido': '', 'correo': '', 'carrera_id': ''}

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        correo = request.form.get('correo', '').strip()
        carrera_id = request.form.get('carrera_id', type=int)

        estudiante = {
            'nombre': nombre,
            'apellido': apellido,
            'correo': correo,
            'carrera_id': carrera_id
        }

        if not nombre or not apellido or not correo or not carrera_id:
            flash('Todos los campos son obligatorios.', 'danger')
        elif len(nombre) > 80 or len(apellido) > 80:
            flash('El nombre y el apellido no pueden superar los 80 caracteres.', 'danger')
        elif len(correo) > 120:
            flash('El correo no puede superar los 120 caracteres.', 'danger')
        elif not EMAIL_REGEX.match(correo):
            flash('El formato del correo electrónico no es válido.', 'danger')
        elif db.existe_correo_estudiante(correo):
            flash('El correo electrónico ya está registrado por otro estudiante.', 'danger')
        elif not db.obtener_carrera_por_id(carrera_id):
            flash('La carrera seleccionada no es válida.', 'danger')
        else:
            try:
                db.insertar_estudiante(nombre, apellido, correo, carrera_id)
                flash('Estudiante registrado exitosamente.', 'success')
                return redirect(url_for('listar_estudiantes'))
            except Exception as e:
                flash(f'Error al registrar estudiante: {e}', 'danger')

    return render_template('estudiantes/form.html', estudiante=estudiante, carreras=carreras, accion='Nuevo')

@app.route('/estudiantes/<int:id>/editar', methods=['GET', 'POST'])
def editar_estudiante(id):
    estudiante_db = db.obtener_estudiante_por_id(id)
    if not estudiante_db:
        abort(404)

    carreras = db.obtener_carreras()
    estudiante = dict(estudiante_db)

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        correo = request.form.get('correo', '').strip()
        carrera_id = request.form.get('carrera_id', type=int)

        estudiante.update({
            'nombre': nombre,
            'apellido': apellido,
            'correo': correo,
            'carrera_id': carrera_id
        })

        if not nombre or not apellido or not correo or not carrera_id:
            flash('Todos los campos son obligatorios.', 'danger')
        elif len(nombre) > 80 or len(apellido) > 80:
            flash('El nombre y el apellido no pueden superar los 80 caracteres.', 'danger')
        elif len(correo) > 120:
            flash('El correo no puede superar los 120 caracteres.', 'danger')
        elif not EMAIL_REGEX.match(correo):
            flash('El formato del correo electrónico no es válido.', 'danger')
        elif db.existe_correo_estudiante(correo, excluir_id=id):
            flash('El correo electrónico ya pertenece a otro estudiante.', 'danger')
        elif not db.obtener_carrera_por_id(carrera_id):
            flash('La carrera seleccionada no es válida.', 'danger')
        else:
            try:
                db.actualizar_estudiante(id, nombre, apellido, correo, carrera_id)
                flash('Estudiante actualizado exitosamente.', 'success')
                return redirect(url_for('listar_estudiantes'))
            except Exception as e:
                flash(f'Error al actualizar estudiante: {e}', 'danger')

    return render_template('estudiantes/form.html', estudiante=estudiante, carreras=carreras, accion='Editar')

@app.route('/estudiantes/<int:id>/eliminar', methods=['POST'])
def eliminar_estudiante(id):
    estudiante = db.obtener_estudiante_por_id(id)
    if not estudiante:
        abort(404)

    try:
        db.borrar_estudiante(id)
        flash('Estudiante eliminado exitosamente.', 'success')
    except Exception as e:
        flash(f'Error al eliminar estudiante: {e}', 'danger')

    return redirect(url_for('listar_estudiantes'))

if __name__ == '__main__':
    app.run(debug=True)