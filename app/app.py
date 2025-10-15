# Importamos las herramientas que necesitamos para crear la página web
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
# Importamos la herramienta para conectar con la base de datos
from flask_sqlalchemy import SQLAlchemy
# Importamos una herramienta para leer datos secretos del sistema
import os

# Creamos una base de datos vacía para guardar información
db = SQLAlchemy()

# Creamos una caja especial para guardar los datos del formulario (nombre y correo)
class Submission(db.Model):
    id = db.Column(db.Integer, primary_key=True) # Un número único para cada dato
    name = db.Column(db.String(100), nullable=False) # El nombre que no puede estar vacío
    email = db.Column(db.String(100), nullable=False) # El correo que no puede estar vacío

# Creamos la función que arma la aplicación
def create_app():
    app = Flask(__name__) # Creamos la aplicación

    # Buscamos la dirección de la base de datos en el sistema
    database_url = os.getenv("DATABASE_URL")
    # Le decimos a la aplicación dónde está la base de datos
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url 
    # Le decimos que no queremos que nos avise cada vez que cambiamos algo en la base de datos
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 
    # Ponemos una llave secreta para proteger la aplicación
    app.secret_key = os.getenv("POSTGRES_PASSWORD", "supersecretkey")
    
    # Le decimos a la base de datos que use nuestra aplicación
    db.init_app(app)
    
    # Creamos todas las cajas (tablas) en la base de datos si no existen
    with app.app_context():
        db.create_all()
    
    # Creamos la página principal, donde está el formulario
    @app.route("/", methods=["GET", "POST"])
    def form():
        # Si alguien envía el formulario (presiona el botón)
        if request.method == "POST":
            name = request.form["name"] # Guardamos el nombre que escribió
            email = request.form["email"] # Guardamos el correo que escribió
            # Creamos un nuevo dato con el nombre y correo
            submission = Submission(name=name, email=email)
            # Guardamos ese dato en la base de datos
            db.session.add(submission)
            db.session.commit()
            # Mostramos un mensaje diciendo que todo salió bien
            flash("¡Formulario enviado exitosamente!", "success")
            # Volvemos a la página principal
            return redirect("/")
        # Si solo está viendo la página, mostramos el formulario
        return render_template("form.html")        
    
    # Devolvemos la aplicación lista para usarse
    return app 

# Si estamos usando este archivo directamente, iniciamos la aplicación
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0")
 