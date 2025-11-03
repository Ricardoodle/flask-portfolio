from flask import Flask, render_template

app = Flask(__name__)

# Nuestros datos siguen siendo los mismos
projects = [
    {
        'title': 'My First Portfolio',
        'description': 'This is the project you are currently looking at. Built with Python and Flask!',
        'date': 'Oct 23, 2025'
    },
    {
        'title': 'Tech Support Automation',
        'description': 'A script to help automate support tickets and user management.',
        'date': 'Sep 15, 2025'
    },
    {
        'title': 'Data Analysis Project',
        'description': 'Analyzed user data to find patterns in tech support requests.',
        'date': 'Aug 01, 2025'
    }
]

# Ruta de INICIO (/)
@app.route('/')
def home():
    # Solo muestra la página de bienvenida
    return render_template('home.html', name='Ricardo')

# Ruta de ACERCA DE (/about)
@app.route('/about')
def about():
    # Muestra la página de "About Me"
    return render_template('about.html', title='About Me')

# Ruta de FOTOS (/projects) - Usaremos esta para nuestros proyectos
@app.route('/projects')
def projects():
    # Muestra la página de proyectos y le pasa los datos
    return render_template('projects.html', title='My Projects', projects=projects)

# Ruta de CONTACTO (/contact)
@app.route('/contact')
def contact():
    # Muestra la página de contacto
    return render_template('contact.html', title='Contact')

if __name__ == '__main__':
    app.run(debug=True)