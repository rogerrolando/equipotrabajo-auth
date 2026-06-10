from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from blueprintapp.auth import bp_auth
from blueprintapp.app import db, bcrypt
from blueprintapp.auth.models import User

@bp_auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            flash('Completa todos los campos', 'danger')
            return render_template('auth/register.html')

        existe = User.query.filter((User.username == username) | (User.email == email)).first()
        if existe:
            flash('Nombre o email ya registrado', 'danger')
            return render_template('auth/register.html')

        hashed = bcrypt.generate_password_hash(password).decode('utf-8')
        nuevo = User(username=username, email=email, password_hash=hashed)
        db.session.add(nuevo)
        db.session.commit()

        flash('Registro exitoso. Inicia sesión', 'success')
        return redirect(url_for('bp_auth.login'))

    return render_template('auth/register.html')

@bp_auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = True if request.form.get('remember') else False

        user = User.query.filter_by(username=username).first()
        if not user or not bcrypt.check_password_hash(user.password_hash, password):
            flash('Credenciales inválidas', 'danger')
            return render_template('auth/login.html')

        login_user(user, remember=remember)
        flash('Has iniciado sesión', 'success')
        next_page = request.args.get('next')
        return redirect(next_page) if next_page else redirect(url_for('bp_core.index'))

    return render_template('auth/login.html')

@bp_auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada', 'success')
    return redirect(url_for('bp_auth.login'))