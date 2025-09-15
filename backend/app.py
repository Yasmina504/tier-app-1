from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Backend is working with MySQL!"

