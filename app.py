from flask import Flask,request,jsonify
app=Flask(__name__)
@app.route('/')
def home():
    return "calc is running"
@app.route('/add',methods=['POST'])
def add():
    data=request.get_json()
    return jsonify({"result :":data['a']+data['b'] })

if __name__=="__main__":
    app.run(debug=True)