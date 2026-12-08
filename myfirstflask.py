from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys 
#import pandas as pd

app = Flask(__name__)
@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Thanyarat"

app = Flask(__name__)
@app.route("/aiprototype")  #บอกว่าเรียกใช้ web ไหน
def hellokku():
    return """<h1>AI Prototye</h1> <h2>department at statistics, Khon Kaen University"""

if __name__ == "__main__":   # run code 
    app.run(host='0.0.0.0',debug=True,port=5005)#host='localhost' = run on internet ,port=5001