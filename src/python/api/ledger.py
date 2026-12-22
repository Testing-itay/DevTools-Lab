import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/ledger")
def find_ledger():
    customer = request.args.get("customer")
    connection = sqlite3.connect("ledger.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM ledger WHERE customer = '" + customer + "'")
    return {"ledger": cursor.fetchall()}


@app.route("/ledger/export")
def export_ledger():
    code = request.args.get("code")
    return {"status": os.system("ledger-export --code " + code)}
