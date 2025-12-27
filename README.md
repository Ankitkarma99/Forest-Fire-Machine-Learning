# 🔥 Forest Fire Weather Index (FWI) Prediction System

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-latest-black)](https://flask.palletsprojects.com/)
[![Pandas](https://img.shields.io/badge/Pandas->=2.0-blue)](https://pandas.pydata.org/)
[![Scikit-Learn](https://img.shields.io/badge/ScikitLearn-1.3+-orange)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📖 Description

Forest fires spread rapidly due to environmental factors like temperature, humidity, wind speed, and more.
This Flask-based **Machine Learning Web App** predicts the **Forest Fire Weather Index (FWI)** using a trained Ridge Regression model.

Users simply input the environmental conditions, and the system estimates the fire danger index instantly.

---

## ⭐ Features

* Predict FWI score using **Ridge Regression**
* Input fields for 9 environmental parameters
* Flask-powered modern web interface
* Uses pre-trained model (`ridge.pkl`) and scaler (`scaler.pkl`)
* Fast prediction through standardized inputs

---

## ⚙️ How It Works

1. User enters values like Temperature, Humidity, Wind Speed, Rain, etc.
2. Input is scaled using `StandardScaler`.
3. Ridge Regression model predicts the **FWI value**.
4. Output is shown on the `home.html` page.

---

## 🧰 Tech Stack

* **Python:** 3.11
* **Flask:** Latest
* **Pandas:** >= 2.0
* **Scikit-Learn:** >= 1.3
* **HTML Templates:** Jinja2

---

## 📦 Requirements

Install all dependencies from `requirements.txt`:

```
numpy  
pandas  
pickle  
scikit-learn  
flask  
```

---

## 🛠️ Installation

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the Flask app:

```bash
python app.py
```

Then open in browser:

```
http://127.0.0.1:5000/
```

### Steps

* Go to **Prediction Page**
* Enter all 9 environmental values
* Click **Predict**
* Get the predicted **FWI score**

---

## 📁 Folder Structure

```
project/
│── app.py
│── forest.ipynb
│── alegrian_forest.csv
│── requirements.txt
│── models/
│     ├── ridge.pkl
│     └── scaler.pkl
│── templates/
│     ├── index.html
│     └── home.html
└── README.md
```

---

## 🤝 Contributing

Pull requests are welcome! Make sure to follow clean & readable coding practices.

---

## 📜 License

MIT License – see LICENSE file for details.

---
