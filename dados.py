from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit_form', methods=['POST'])
def submit_form():
    name = request.form.get('name')
    gmail = request.form.get('gmail')
    address = request.form.get('address')
    date = request.form.get('date')

    with open('form.txt', 'a') as f:
        f.write("Nome: " + name + "\n")
        f.write("Gmail: " + gmail + "\n")
        f.write("Endereço: " + address + "\n")
        f.write("Data: " + date + "\n")
        f.write("--------------------------\n")

    return render_template(
        'form_result.html',
        name=name,
        gmail=gmail,
        address=address,
        date=date
    )

if __name__ == '__main__':
    app.run(debug=True)
