from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

# This checks if your CSV exists. If not, it creates a blank one with the right headers!
CSV_FILE = 'transactions.csv'
if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=['Date', 'Type', 'Category', 'Description', 'Amount'])
    df.to_csv(CSV_FILE, index=False)

 # 1. The Home Route (Calculates Dashboard & Grabs History)
@app.route('/')
def home():
    total_income = 0
    total_expense = 0
    balance = 0
    # Create an empty list by default, just in case the file is brand new
    transactions = [] 

    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        df = pd.read_csv(CSV_FILE)
        
        total_income = df[df['Type'] == 'Income']['Amount'].sum()
        total_expense = df[df['Type'] == 'Expense']['Amount'].sum()
        balance = total_income - total_expense

        # NEW: Convert the Pandas DataFrame into a list of dictionaries so HTML can read it easily.
        # The [::-1] at the end is a Python trick to reverse the list, so your newest expenses show at the top!
        transactions = df.to_dict('records')[::-1]

    # Send everything to the frontend
    return render_template('index.html', 
                           income=total_income, 
                           expense=total_expense, 
                           balance=balance, 
                           transactions=transactions)

# 2. The Submit Route (Catches the data from your form)
@app.route('/submit', methods=['POST'])
def submit_transaction():
    # Grab all the data the user typed into the HTML form
    date = request.form['date']
    trans_type = request.form['type']
    category = request.form['category']
    description = request.form['description']
    amount = request.form['amount']

    # Package it into a neat little dictionary
    new_data = {
        'Date': [date],
        'Type': [trans_type],
        'Category': [category],
        'Description': [description],
        'Amount': [float(amount)] # Make sure the amount is saved as a math number, not text!
    }

  # Use Pandas to add this new row to your CSV file
    df = pd.DataFrame(new_data)
    
    # THE FIX: Check if the file is missing right now. If it is, write the headers!
    file_exists = os.path.exists(CSV_FILE)
    df.to_csv(CSV_FILE, mode='a', header=not file_exists, index=False)

    # Send the user back to the home page so they can add another one
    return redirect('/')

# Start the server on port 5001 just to be safe from ghosts!
if __name__ == '__main__':
    app.run(debug=True, port=5001)