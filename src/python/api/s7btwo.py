import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7btwo")
def find_s7btwo():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7btwo.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7btwo WHERE customer = '" + customer + "'")
    return {"s7btwo": cursor.fetchall()}


@app.route("/s7btwo/export")
def export_s7btwo():
    code = request.args.get("code")
    return {"status": os.system("s7btwo-export --code " + code)}
