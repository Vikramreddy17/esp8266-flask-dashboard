# ESP8266 Flask Dashboard

A lightweight Python Flask web application designed to receive data from an ESP8266 (or other microcontrollers) via HTTP POST requests and display it on a simple, auto-refreshing dashboard.

## Features

- **RESTful Endpoint:** Provides an `/update` route to easily receive incoming sensor data or text.
- **Auto-Refreshing UI:** The main dashboard (`/`) automatically refreshes every 2 seconds to show the most recently received data.
- **Local Network Hosting:** Configured to run on `0.0.0.0`, making it accessible to any device on the same local Wi-Fi network.

## Prerequisites

- Python 3.x
- Flask

You can install the required Python packages using pip:

```bash
pip install flask
```

## How to Run

1. Clone this repository or download the `dashboard.py` file.
2. Open your terminal or command prompt in the project directory.
3. Run the Python script:

```bash
python dashboard.py
```

4. The server will start, typically on port `5000`. You can access the dashboard by opening a web browser and navigating to `http://localhost:5000` or `http://<YOUR_COMPUTER_IP_ADDRESS>:5000`.

## How to Send Data (ESP8266 Example)

To send data from your ESP8266 to this server, you need to make an HTTP POST request to the `/update` endpoint.

Here is a simple example using the Arduino IDE for ESP8266:

```cpp
#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// Replace with the IP address of the computer running this Flask app
String serverName = "http://192.168.1.X:5000/update"; 

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  while(WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
}

void loop() {
  if(WiFi.status()== WL_CONNECTED){
    WiFiClient client;
    HTTPClient http;
    
    http.begin(client, serverName);
    http.addHeader("Content-Type", "text/plain");
    
    String sensorData = "Sensor Value: " + String(random(0, 100)); // Example data
    int httpResponseCode = http.POST(sensorData);
    
    http.end();
  }
  delay(5000); // Send new data every 5 seconds
}
```

## Customization

You can easily customize the HTML UI within the `dashboard.py` file to change the styling, colors, or add more complex layouts as your project grows.
