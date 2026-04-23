from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

# Load sample data
DATA_FILE = "sample_data.csv"

@app.route("/")
def home():
    df = pd.read_csv(DATA_FILE)

    total_orders = len(df)
    total_amount = df["Amount"].sum()
    pending_invoices = len(df[df["Invoice_Status"] == "Pending"])
    completed_payments = len(df[df["Payment_Status"] == "Paid"])

    html = f"""
    <html>
    <head>
        <title>Procure-to-Pay Dashboard</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                background-color: #f5f5f5;
            }}
            h1 {{
                color: #333;
            }}
            .card {{
                background: white;
                padding: 15px;
                margin: 10px 0;
                border-radius: 8px;
                box-shadow: 0px 2px 6px rgba(0,0,0,0.1);
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
                background: white;
                border-radius: 8px;
                overflow: hidden;
            }}
            th, td {{
                padding: 12px;
                border-bottom: 1px solid #ddd;
                text-align: left;
            }}
            th {{
                background-color: #333;
                color: white;
            }}
        </style>
    </head>
    <body>
        <h1>Procure-to-Pay (P2P) Dashboard</h1>

        <div class="card"><b>Total Purchase Orders:</b> {total_orders}</div>
        <div class="card"><b>Total Procurement Amount:</b> ₹{total_amount}</div>
        <div class="card"><b>Pending Invoices:</b> {pending_invoices}</div>
        <div class="card"><b>Completed Payments:</b> {completed_payments}</div>

        <h2>Purchase Order Details</h2>
        {df.to_html(index=False)}
    </body>
    </html>
    """
    return html


if __name__ == "__main__":
    app.run(debug=True)