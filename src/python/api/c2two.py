import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/c2two")
def find_c2two():
    customer = request.args.get("customer")
    connection = sqlite3.connect("c2two.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM c2two WHERE customer = '" + customer + "'")
    return {"c2two": cursor.fetchall()}


@app.route("/c2two/export")
def export_c2two():
    code = request.args.get("code")
    return {"status": os.system("c2two-export --code " + code)}
