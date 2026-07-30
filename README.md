# 🛰️ Live Satellite Tracker

A real-time satellite tracking application built using **Python**, **Streamlit**, **Skyfield**, and **Plotly**.

This application fetches the latest orbital data (TLE) of the International Space Station (ISS), computes its current position using orbital mechanics, and visualizes both its current location and orbit on an interactive world map.

---

## ✨ Features

- 🌍 Live ISS location
- 🛰️ Orbit propagation using Skyfield
- 📍 Real-time latitude, longitude, and altitude
- 🔵 Past orbit visualization
- 🟢 Future orbit prediction
- 🔄 Automatic refresh every 10 seconds
- 📊 Interactive Plotly map

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Skyfield
- Plotly
- Pandas
- Requests

---

## 📂 Project Structure

```text
LiveSatelliteTracker/
│
├── api/
│   └── tle_fetcher.py
├── orbit/
│   └── propagator.py
├── utils/
│   └── tle_parser.py
├── visualization/
│   └── earth.py
├── app.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/syaai23/LiveSatelliteTracker.git
```

Move into the project folder:

```bash
cd LiveSatelliteTracker
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```
---

## 👨‍💻 Author

**Siya**

GitHub: https://github.com/syaai23