import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7atwo")
def find_s7atwo():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7atwo.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7atwo WHERE customer = '" + customer + "'")
    return {"s7atwo": cursor.fetchall()}


@app.route("/s7atwo/export")
def export_s7atwo():
    code = request.args.get("code")
    return {"status": os.system("s7atwo-export --code " + code)}
