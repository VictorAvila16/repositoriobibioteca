from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tienda')
def tienda():
    return render_template('tienda.html')

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/entrada')
def entrada():
    return render_template('entrada.html')

@app.route('/galeria')
def galeria():      
    return render_template('galeria.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():     
    return render_template('register.html')



if __name__ == '__main__':
    app.run(debug=True)