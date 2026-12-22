import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7ctwo")
def find_s7ctwo():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7ctwo.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7ctwo WHERE customer = '" + customer + "'")
    return {"s7ctwo": cursor.fetchall()}


@app.route("/s7ctwo/export")
def export_s7ctwo():
    code = request.args.get("code")
    return {"status": os.system("s7ctwo-export --code " + code)}
