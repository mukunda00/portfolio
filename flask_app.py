from flask import Flask, send_from_directory
app = Flask(__name__)
@app.route('/')
def home():
   return send_from_directory('/home/mukunda00/portfolio' , 'index.html')
@app.route('/<path:p>')
def files(p):
   return send_from_directory('/home/mukunda00/portfolio' ,p)
