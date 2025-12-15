from flask import Flask, render_template, request, url_for, redirect
import requests

app = Flask(__name__)

API_URL = 'https://open.er-api.com/v6/latest/USD'

conversion_history = []

def get_conversion_rates():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json().get('rates', {})
    except requests.exceptions.RequestException as e:
        print(f"Error fetching conversion rates: {e}")
        return None


@app.route('/', methods =['GET', 'POST'])
def index():
    global conversion_history

    if request.method == 'POST':
        amount = float(request.form['amount'])
        target_currency = request.form['to_currency']

        rates = get_conversion_rates()
        if rates:
            if target_currency in rates:
                converted_amount = amount * rates[target_currency]
                conversion_history.append({
                    'amount' : amount,
                    'from_currency': 'USD',
                    'to_currency': target_currency,
                    'converted_amount': converted_amount
                })
                return redirect(url_for('index'))
            else: return render_template('index.html', error = "invalid currency selected", history = conversion_history)
        else: return render_template('index.html', error = "Falied to fetch conversion rates", history = converstion_history)
    return render_template('index.html', history = conversion_history)

if __name__ == '__main__':
    app.run(debug=True, port=5001)