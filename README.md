# 🔐 AI-Based Network Intrusion Detection System

An **AI-powered Network Intrusion Detection System (NIDS)** built using **Machine Learning and Streamlit**.  
This project simulates network traffic and detects whether the traffic is **normal or malicious** using a **Random Forest Classifier**.

---

## 📌 Project Overview

Network security is a critical concern in modern systems. This project demonstrates how **machine learning** can be applied to analyze network traffic features and detect intrusions in real time.

The application provides:
- Simulated network traffic generation
- Machine learning–based intrusion detection
- Interactive web dashboard using Streamlit
- Visualization using confusion matrix

---

## 🚀 Features

- 📊 Dataset preview
- ⚙️ Simulation mode & real dataset mode
- 🤖 Random Forest–based intrusion detection
- 📈 Accuracy evaluation
- 🔥 Confusion matrix visualization
- 🌐 Live traffic simulator (real-time prediction)
- 🖥️ User-friendly Streamlit interface

---

## 🧠 Machine Learning Model

- **Algorithm:** Random Forest Classifier  
- **Train/Test Split:** 80% / 20%  
- **Evaluation Metric:** Accuracy Score  

### Input Features:
- Packet Size
- Duration
- Source Bytes
- Destination Bytes

### Output:
- `0` → Normal Traffic  
- `1` → Intrusion Detected  

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Pandas & NumPy**
- **Scikit-learn**
- **Seaborn & Matplotlib**
