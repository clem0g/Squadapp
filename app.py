#This impprt flask so I can use it as a server
from flask import Flask, render_template 

# This creates the name of the server
app = Flask(__name__)

#This takes the user to the homepage(/)
@app.route('/')

# This function prints the html for the homepage(what is seen on website)
def home():
    # This loads up the html file
    return render_template('home.html')

# This takes user to the connect page (/connect)
@app.route('/connect')
    # This prints the html for the connect page
def connect():
    return render_template('connect.html')

#This takes user to the discussion page (/discussion)
@app.route('/discussion')
    # This prints the html for the discussion page
def discussion():
    return render_template('discussion.html')

#This takes user to the learning page (/learning)
@app.route('/learning')
    # This prints the html for the learning page
def learning():
    return render_template('learning.html')

#This takes user to the profile page (/profile)
@app.route('/profile')
    # This prints the html for the profile page
def profile():
    return render_template('profile.html')

#This takes user to the squads page (/squads)
@app.route('/squads')
    # This prints the html for the squads page
def squads():
    return render_template('squads.html')

# this ensures the server it connects too is my main server; incase file is somewhere else
if __name__ == '__main__':
    # This runs the server. Updates automatically. Debugs on auto and prints my code on my webpage.
    app.run(debug=True)