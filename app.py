from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

with open('house_model.pkl', 'rb') as f:
    model, columns = pickle.load(f)

@app.route('/')
def home():
    locations = sorted(columns[3:])
    return render_template('index.html', locations=locations)

@app.route('/predict', methods=['POST'])
def predict():
    location = request.form['location'].strip()
    sqft = float(request.form['sqft'])
    bath = int(request.form['bath'])
    bhk = int(request.form['bhk'])

    row = pd.DataFrame([[0] * len(columns)], columns=columns)
    row['total_sqft'] = sqft
    row['bath'] = bath
    row['bhk'] = bhk

    if location in columns:
        row[location] = 1

    price = model.predict(row)[0]
    result = str(round(price, 2)) + " Lakh"
    return render_template('index.html', result=result, locations=sorted(columns[3:]))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
