# -*- coding: utf-8 -*-
"""
Created on Thu Apr  9 13:28:54 2026

@author: Sujan Subedi
"""

import requests
import pandas as pd

def calculate_solar_output():
    # 1. System Parameters
    SYSTEM_CAPACITY_KW = 10.0  # 10 kWp solar roof
    PERFORMANCE_RATIO = 0.80   # 80% efficiency (accounting for inverter losses, heat, dust)
    STANDARD_TEST_CONDITION = 1000.0 # W/m^2 (Standard solar irradiance)

    # 2. Location Setup (Erlangen, Bavaria)
    latitude = 49.5909
    longitude = 11.0078
    
    # 3. Fetch real-time solar radiation data for today from Open-Meteo API
    print("Fetching weather data for Erlangen...")
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&hourly=shortwave_radiation"
        f"&timezone=Europe%2FBerlin"
        f"&forecast_days=1"
    )
    
    response = requests.get(url)
    data = response.json()

    # Extract time and radiation (W/m^2) lists from the JSON response
    times = data['hourly']['time']
    radiation_w_m2 = data['hourly']['shortwave_radiation']

    # 4. Calculate the power output for each hour
    results = []
    total_energy_kwh = 0.0

    for i in range(len(times)):
        time_str = times[i][-5:] # Get just the HH:MM part of the time string
        rad = radiation_w_m2[i]
        
        # Physics calculation:
        # Power (kW) = 10kW * (Current Irradiance / 1000) * 0.80
        power_kw = SYSTEM_CAPACITY_KW * (rad / STANDARD_TEST_CONDITION) * PERFORMANCE_RATIO
        
        # Add to daily total (since it's hourly, kW = kWh for that hour)
        total_energy_kwh += power_kw
        
        results.append({
            "Time": time_str,
            "Solar Irradiance (W/m²)": rad,
            "Est. Power Output (kW)": round(power_kw, 2)
        })

    # 5. Display the results beautifully using Pandas
    df = pd.DataFrame(results)
    
    print("\n--- Hourly Solar Production Forecast for Erlangen ---")
    print(df.to_string(index=False))
    
    print("\n--- Daily Summary ---")
    print(f"Total Estimated Energy Generated Today: {round(total_energy_kwh, 2)} kWh")
    
    # Quick financial calculation (Average electricity price in Germany is ~0.35 EUR/kWh)
    money_saved = total_energy_kwh * 0.35
    print(f"Money saved today if fully consumed: €{round(money_saved, 2)}")

if __name__ == "__main__":
    calculate_solar_output()