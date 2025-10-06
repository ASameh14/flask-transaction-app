# Import libraries
from flask import Flask, redirect, request, render_template, url_for
# Instantiate Flask functionality
app = Flask(__name__)

# Sample data
transactions = [
    {'id': 1, 'date': '2023-06-01', 'amount': 100},
    {'id': 2, 'date': '2023-06-02', 'amount': -200},
    {'id': 3, 'date': '2023-06-03', 'amount': 300}
]
# Read operation
@app.route('/', methods=['GET'])
def get_transactions():
    return render_template('transactions.html', transactions=transactions)
# Create operation
@app.route('/add', methods=["GET", 'POST'])
def add_transaction():
    if request.method == "GET":
        return render_template('form.html')
    elif request.method == "POST":
        transaction = {
            'id': len(transactions) + 1,            # Generate a new ID based on the current length of the transactions list
            'date': request.form['date'],           # Get the 'date' field value from the form
            'amount': float(request.form['amount']) # Get the 'amount' field value from the form and convert it to a float
        }
        transactions.append(transaction)           # Add the new transaction to the transactions list
        return redirect(url_for('get_transactions')) # Redirect to the main transactions page
# Update operation
@app.route('/edit/<int:transaction_id>', methods=["GET", 'POST'])
def edit_transaction(transaction_id):
    if request.method == "GET":
        for i in transactions:
            if i["id"] == transaction_id:
                return render_template('form.html', transaction=i)
    elif request.method == "POST":
        date = request.form['date']           # Get the 'date' field value from the form
        amount = float(request.form['amount'])# Get the 'amount' field value from the form and convert it to a float
        for i in transactions:
            if i["id"] == transaction_id:
                i["date"] = date
                i["amount"] = amount
                break
        return redirect(url_for('get_transactions'))
    return {"message": "Transaction not found"}, 404

# Delete operation
@app.route("/delete/<int:transaction_id>")
def delete_transaction (transaction_id):
    for i in transactions:
        if i["id"] == transaction_id:
            transactions.remove(i)
            break
    return redirect(url_for("get_transactions"))

#search operation
@app.route('/search', methods=['GET', 'POST'])
def search_transaction():
    if request.method == 'POST':
        min_amount = float(request.form['min_amount'])
        max_amount = float(request.form['max_amount'])
        if min_amount > max_amount:
            min_amount, max_amount = max_amount, min_amount

        filtered_transactions = [t for t in transactions if min_amount <= t.get('amount', 0) <= max_amount]
        return render_template('transactions.html', transactions=filtered_transactions)
    return render_template('search.html')

#balance operation
@app.route('/balance')
def total_balance():
    sum=0
    for i in transactions:
        sum=sum+i["amount"]
    return "Total Balance: " + str(sum)    
    
# Run the Flask app global transactions
if __name__ == "__main__":
    app.run(debug=True)