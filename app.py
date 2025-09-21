from flask import Flask, render_template, request
import helper
import pickle

# Load model
model = pickle.load(open('model.pkl', 'rb'))

# Initialize Flask app
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        q1 = request.form.get('question1')
        q2 = request.form.get('question2')

        if q1 and q2:
            query = helper.query_point_creator(q1, q2)
            prediction = model.predict(query)[0]

            result = "Duplicate" if prediction else "Not Duplicate"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
