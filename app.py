from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime  

app = Flask(__name__)

# Telling app the location of database:
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'

# Initializing the database:
db = SQLAlchemy(app) 

# Creating our model:
class TaskMaster(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    content = db.Column(db.String(200), nullable = False)
    date_created = db.Column(db.DateTime, default = datetime.now)

    def __repr__(self):
        return '<Task %r>' % self.id 

# Defining the index route
# Adding 2 methods that app.route() can accept:
@app.route('/', methods = ['POST', 'GET'])

def index():

    # If we were to submit that form:
    if request.method == 'POST':

        # Creating a new task from that input
        task_content = request.form['content']

        new_task = TaskMaster(content = task_content) 

        # Pushing it to our database:
        try:
            db.session.add(new_task) # Adding new_task into our database session

            db.session.commit()

            return redirect('/') # Redirecting us back to our index.html page

        except:
            return 'There was an issue adding your task'

    else:
        tasks = TaskMaster.query.order_by(TaskMaster.date_created).all()

        return render_template('index.html', tasks = tasks)

# Setting up a new route for delete part:
@app.route('/delete/<int:id>')

def delete(id):

    task_to_delete = TaskMaster.query.get_or_404(id) # This will attempt to get the task by that task by the id
    # And if it doesn't exist, it's just going to 404

    try:

        db.session.delete(task_to_delete)

        db.session.commit()
        
        return redirect('/')
    
    except:

        return "There was a problem deleting that task" # Returning that string with our error message


@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    task = TaskMaster.query.get_or_404(id) # We are just getting the task from the id here

    if request.method == 'POST':
        task.content = request.form['content']

        try:
            db.session.commit()
            return redirect('/')

        except:
            return "There was an issue updating your task."

    else:
        return render_template('update.html', task=task)

if __name__ == "__main__":
    app.run(debug=True)