import json

def print_report():

    with open("report.json","r",encoding="utf8") as file:

        report=json.load(file)

    transaction={

        "transaction_id":100,

        "status":"SUCCESS",

        "report":report["report_id"]

    }

    print(transaction)