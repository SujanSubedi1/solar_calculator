# ☀️ Solar Power Output Calculator (Erlangen)

## About The Project
This is a Python-based thermodynamic and financial simulation tool. It calculates the theoretical hourly power output of a 10kWp solar roof located in Erlangen, Bavaria. 

Instead of using static estimates, this script connects to the **Open-Meteo REST API** to pull **real-time, hourly shortwave solar radiation data** for today's forecast. 

This project bridges the gap between Clean Energy Processes and software engineering by automating the calculation of:
* Hourly estimated power output (kW)
* Total daily energy generated (kWh)
* Financial savings based on average German electricity prices (€0.35/kWh)

## 🛠️ Built With
* **Python** 
* **Pandas** (for data structuring and visualization)
* **Requests** (for REST API integration)

## 🚀 How to Run It
1. Ensure you have Python installed.
2. Install the required libraries:


    ```bash
   pip install requests pandas
