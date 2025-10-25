from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    mood = request.form.get('mood')
    if mood == "happy":
        suggestion = "Have some ice cream 🍦!"
    elif mood == "tired":
        suggestion = "Grab a cup of coffee ☕!"
    else:
        suggestion = "Take a break and relax 😌!"
    return render_template('result.html', mood=mood, suggestion=suggestion)

if __name__ == '__main__':
    app.run(debug=True)
