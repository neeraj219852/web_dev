from flask import Flask,render_template, jsonify
import mysql.connector



app = Flask(__name__)

@app.route("/test", methods=["GET"])
def test():
    return "<h1>hello World</h1>"

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/data", methods=["GET"])
def data():
    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root1",
        database="FLASK"


    )

    cursor=db.cursor()
    cursor.execute("select * from usersauth")

    data=cursor.fetchall()
    return jsonify(data)
    

    


if __name__ == "__main__":
    app.run(debug=True) 