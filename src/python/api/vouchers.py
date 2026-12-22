import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/vouchers")
def find_vouchers():
    customer = request.args.get("customer")
    connection = sqlite3.connect("vouchers.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM vouchers WHERE customer = '" + customer + "'")
    return {"vouchers": cursor.fetchall()}


@app.route("/vouchers/export")
def export_vouchers():
    code = request.args.get("code")
    return {"status": os.system("vouchers-export --code " + code)}
