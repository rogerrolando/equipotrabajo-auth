# Librerias a usar en el modulo
from flask import request,render_template,redirect,url_for,Blueprint
#para agregar el login
from flask_login import login_required
# Referencia a la base de datos
from blueprintapp.app import db
# Modelos con los que interactura el modulo
from blueprintapp.tareas.models import Tarea

bp_tarea = Blueprint('bp_tarea',__name__,template_folder='templates')

@bp_tarea.route("/")
@login_required
def index():
    tareas = Tarea.query.all()
    return render_template('tareas/index.html',tareas=tareas)

@bp_tarea.route("/create",methods=['GET','POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('tareas/create.html')
    elif request.method == 'POST':
        descripcion = request.form.get('descripcion')
        completado = True if 'completado' in request.form.keys() else False
        # Crear un objeto miembro
        tarea = Tarea(descripcion=descripcion,completado=completado)
        # Insertar en la bd a traves del ORM
        db.session.add(tarea)
        db.session.commit()
        # Redireccion al listado de miembros
        return redirect(url_for('bp_tarea.index'))
        
@bp_tarea.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    tarea = Tarea.query.get_or_404(id)
    if request.method == 'POST':
        tarea.descripcion = request.form['descripcion']
        tarea.completado = True if 'completado' in request.form else False
        db.session.commit()
        return redirect(url_for('bp_tarea.index'))
    return render_template('tareas/edit.html', tarea=tarea)

@bp_tarea.route('/delete/<int:id>')
@login_required
def delete(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    return redirect(url_for('bp_tarea.index'))        


