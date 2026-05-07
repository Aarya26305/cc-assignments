from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():

    return '''
    <h1>Student CGPA Calculator</h1>

    <form action="/calculate">

        Subject 1 GPA:
        <input type="number" step="0.01" name="s1"><br><br>

        Subject 2 GPA:
        <input type="number" step="0.01" name="s2"><br><br>

        Subject 3 GPA:
        <input type="number" step="0.01" name="s3"><br><br>

        Subject 4 GPA:
        <input type="number" step="0.01" name="s4"><br><br>

        <input type="submit" value="Calculate CGPA">

    </form>
    '''

@app.route('/calculate')
def calculate():

    s1 = float(request.args.get('s1'))
    s2 = float(request.args.get('s2'))
    s3 = float(request.args.get('s3'))
    s4 = float(request.args.get('s4'))

    cgpa = (s1 + s2 + s3 + s4) / 4

    return f"<h2>Your CGPA is: {round(cgpa,2)}</h2>"

if __name__ == '__main__':
    app.run()