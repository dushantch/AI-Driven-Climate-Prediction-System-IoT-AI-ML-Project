# 🌍 AI-Driven Climate Prediction System

### IoT & AI/ML Based Rainfall Forecasting

## 📌 Overview

The AI-Driven Climate Prediction System is an end-to-end IoT and Machine
Learning project that predicts rainfall using environmental parameters
such as temperature, humidity, and atmospheric pressure.

The system simulates IoT sensor data, processes it using a trained
Random Forest Machine Learning model, and provides real-time rainfall
predictions through a Flask-based REST API and a web dashboard.

This project demonstrates integration of IoT, AI/ML, Backend
Development, and Web Technologies into a complete working system.

------------------------------------------------------------------------

## 🎯 Project Objectives

-   Build a climate prediction system using Machine Learning
-   Simulate real-time IoT environmental data
-   Develop a REST API for model inference
-   Create a simple web-based dashboard
-   Demonstrate full-stack AI deployment workflow

------------------------------------------------------------------------

## 🛠 Tech Stack

-   Programming Language: Python
-   Machine Learning: Scikit-learn (Random Forest Regressor)
-   Backend Framework: Flask
-   Data Processing: Pandas, NumPy
-   Frontend: HTML, CSS, JavaScript
-   Model Serialization: Joblib
-   Containerization (Optional): Docker

------------------------------------------------------------------------

## 🏗 System Architecture

1.  IoT Sensor Simulator -- Generates real-time environmental data and
    sends it to backend API.
2.  Machine Learning Model -- Predicts rainfall (in mm) and is saved as
    model.pkl.
3.  Flask Backend API -- Provides /predict endpoint for inference.
4.  Web Dashboard -- Accepts user input and displays rainfall prediction
    instantly.

------------------------------------------------------------------------

## 🚀 Installation & Setup

### 1️⃣ Clone Repository

git clone
https://github.com/yourusername/AI-Driven-Climate-Prediction-System.git
cd AI-Driven-Climate-Prediction-System

### 2️⃣ Install Dependencies

cd backend pip install -r requirements.txt

### 3️⃣ Train Model

python train_model.py

### 4️⃣ Start Server

python app.py

### 5️⃣ Run IoT Simulator (Optional)

cd iot_simulator python sensor_simulator.py

### 6️⃣ Open Frontend

Open frontend/index.html in your browser.

------------------------------------------------------------------------

## 📡 API Example

Request: { "temperature": 30, "humidity": 70, "pressure": 1000 }

Response: { "predicted_rainfall": 5.32 }

------------------------------------------------------------------------

## 📈 Future Enhancements

-   Real IoT hardware integration (ESP32 / Raspberry Pi)
-   LSTM Deep Learning model
-   Cloud deployment (AWS / Azure)
-   Live weather API integration
-   Real-time visualization dashboard

------------------------------------------------------------------------

## 👨‍💻 Author

Dixhant Chaudhary\
AI & Full-Stack Development Enthusiast

------------------------------------------------------------------------

## 📜 License

This project is open-source for educational and research purposes.
