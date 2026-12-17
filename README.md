# Bengaluru House Price Prediction

A web app that predicts house prices in Bengaluru (in lakh) from location, total sqft, bathrooms and BHK.

## What I did
- Cleaned a dataset of about 13,300 house listings
- Converted sqft ranges to numbers and removed outliers (9,665 rows left)
- Applied one-hot encoding on location
- Compared Linear Regression (R2 0.85) and Random Forest (R2 0.81)
- Built a Flask web app with an HTML/CSS form

## Tech Stack
Python, pandas, scikit-learn, Flask, HTML, CSS

## How to run
```
pip3 install flask pandas scikit-learn==1.6.1
python3 app.py
```
Then open http://127.0.0.1:5001
