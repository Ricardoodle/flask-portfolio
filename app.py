from flask import Flask, render_template

# I am initializing my Flask application
app = Flask(__name__)

# This is my "dummy data" for all my projects
# I'm storing it as a list of dictionaries
projects = [
    {
        'title': 'My First Portfolio',
        'description': 'This is the project I am currently working on. Built with Python and Flask!',
        'date': 'Oct 23, 2025'
    },
    {
        'title': 'Tech Support Automation',
        'description': 'A script I wrote to help automate support tickets and user management.',
        'date': 'Sep 15, 2025'
    },
    {
        'title': 'Data Analysis Project',
        'description': 'Here, I analyzed user data to find patterns in tech support requests.',
        'date': 'Aug 01, 2025'
    }
]

# I am defining the route for my Home page (/)
@app.route('/')
def home():
    # When a user visits, I will show them 'home.html' and pass in my name
    return render_template('home.html', name='Ricardo')

# I am defining the route for my "About Me" page
@app.route('/about')
def about():
    # I will show the 'about.html' template and pass in a custom title
    return render_template('about.html', title='About Me')

# I am defining the route for my "Projects" page
@app.route('/projects')
def projects():
    # I will show 'projects.html' and pass in my entire 'projects' list
    return render_template('projects.html', title='My Projects', projects=projects)

# I am defining the route for my "Contact" page
@app.route('/contact')
def contact():
    # I will show the 'contact.html' template
    return render_template('contact.html', title='Contact')

# This line ensures that I can run the app directly with 'py app.py'
if __name__ == '__main__':
    # I'm running the app in 'debug mode' so it reloads automatically when I save changes
    app.run(debug=True)
