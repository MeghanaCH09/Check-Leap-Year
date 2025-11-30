from flask import Flask, render_template, request

app = Flask (__name__)

@app.route("/")
def home():
    return render_template("index.html", result=None, error=None)

@app.route("/check", methods=['POST'])
def check():
    try:
        year=int(request.form['year'])

        if(year % 4 == 0 and year % 100 != 0) or ( year % 400 == 0):
            result= f"{year} is a leap year."
        else:
            result = f"{year} is NOT a leap year."
        
        return render_template("index.html", result=result, error=None)
    
    except ValueError:
        return render_template("index.html", result=None, error="Please enter a valid year")
    
if __name__ == "__main__":
    app.run(debug=True)