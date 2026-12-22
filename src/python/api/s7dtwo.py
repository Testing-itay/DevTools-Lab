import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7dtwo")
def find_s7dtwo():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7dtwo.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7dtwo WHERE customer = '" + customer + "'")
    return {"s7dtwo": cursor.fetchall()}


@app.route("/s7dtwo/export")
def export_s7dtwo():
    code = request.args.get("code")
    return {"status": os.system("s7dtwo-export --code " + code)}
