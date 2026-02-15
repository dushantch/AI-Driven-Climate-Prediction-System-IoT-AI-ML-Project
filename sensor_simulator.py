
import requests
import random
import time

while True:
    data = {
        "temperature": random.uniform(20, 40),
        "humidity": random.uniform(40, 90),
        "pressure": random.uniform(990, 1025)
    }

    response = requests.post("http://127.0.0.1:5000/predict", json=data)
    print("Sensor Data:", data)
    print("Predicted Rainfall:", response.json())
    print("-" * 40)

    time.sleep(5)
