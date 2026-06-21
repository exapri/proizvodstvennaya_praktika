import pandas as pd
import json

def create_report():

    df = pd.read_excel("АО 345 МЗ_2011-2019.xlsx")

    report = {

        "report_id":1,

        "organization":"АО 345 МЗ",

        "rows":len(df),

        "status":"created"

    }

    with open("report.json","w",encoding="utf8") as file:

        json.dump(report,file,ensure_ascii=False,indent=4)

    print("JSON создан")