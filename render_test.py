from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')

with app.app_context():
    rendered = render_template('result.html',
                               grievance='Test grievance',
                               prediction='High',
                               labels=['low','medium','high','invalid'],
                               probabilities=[0.1,0.2,0.6,0.1])
    # Print a small slice to verify JSON is embedded
    start = rendered.find('const labels')
    print(rendered[start:start+200])
