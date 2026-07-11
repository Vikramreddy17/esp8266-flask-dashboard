from flask import Flask, request

app = Flask(__name__)

# This variable will store our incoming data
latest_data = "No data received yet."

@app.route('/update', methods=['POST'])
def update_data():
    global latest_data
    # Get the data sent by the ESP8266
    latest_data = request.data.decode('utf-8')
    print(f"Received new data: {latest_data}")
    return "Data received successfully!", 200

@app.route('/')
def dashboard():
    # A very simple webpage to show the data
    html = f"""
    <html>
        <head>
            <title>ESP8266 Dashboard</title>
            <meta http-equiv="refresh" content="2"> </head>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>My ESP8266 Dashboard</h1>
            <h2>Latest Data Received:</h2>
            <h1 style="color: blue; font-size: 50px;">{latest_data}</h1>
        </body>
    </html>
    """
    return html

if __name__ == '__main__':
    # Run the server on your local network
    app.run(host='0.0.0.0', port=5000)