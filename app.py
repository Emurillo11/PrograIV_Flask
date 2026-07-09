# Laboratorio S08
from flask import Flask
 
app = Flask(__name__)
 
@app.route('/')
def inicio():
    return '<h1>Cambio de titulo de la pagina principal</h1><p>Laboratorio S07b - Programación IV</p>'
 
@app.route('/acerca')
def acerca():
     return '<h1>Acerca del estudiante</h1>' \
            '<p>Nombre: Emily Murillo E.</p>' \
            '<p>Esperamos poder hacer una web interactiva y con DB</p>'
 
@app.route('/contacto')
def contacto():
     return '<h1>Correo institucional </h1>' \
            '<p>Correo: institucion@laupoli.cr. </p>' \


if __name__ == '__main__':
 app.run(debug=True)
 