from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import requests
from werkzeug.security import generate_password_hash, check_password_hashnder_template

app = Flask(__name__)

USUARIOS_REGISTRADOS = {
    'usuario@ejemplo.com': {
        'password': generate_password_hash('contrasenia'),
        'nombre': 'Usuario Ejemplo',
    }
}

@app.route('/iniciodesecion.html', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    usuario = USUARIOS_REGISTRADOS.get(username)


    if usuario and check_password_hash(usuario['password'], password):
        session['user'] = username
        return redirect(url_for('index'))

    flash("Usuario o contraseña incorrectos")
    return redirect(url_for('login'))

@app.route('/inicaiarsecio.html')
def iniciar_sesion():
    return render_template('login.html')

@app.route('/inicaiarsecio.html', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    usuario = USUARIOS_REGISTRADOS.get(username)


    if usuario and check_password_hash(usuario['password'], password):
        session['user'] = username
        return redirect(url_for('index'))

    flash("Usuario o contraseña incorrectos")
    return redirect(url_for('login'))

@app.route('/perfil_del_usuario')
def perfil_de_usuario():

    usuario = session.get('user')

    if not usuario:
        return redirect(url_for('inicaiarsecio.html')) 
    return render_template('perfil_del_usuario.html', usuario=usuario)


@app.route('/recuperar_contraseña')
def recuperar_contraseña():
    return render_template('recuperar_contraseña.html')

@app.route('/registro')
def registro():
    return render_template('registro.html')

if __name__ == '__main__':
    app.run(debug=True)