# The Data Weaver - Weather vs Food Orders

This project combines *weather data* and *food orders* to see how weather
(Sunny / Rainy / Cloudy) affects what people order.

Built for the *AI for Bharat – The Data Weaver* challenge.

## Features

- Merge two datasets on the date column:
  - weather.csv (max/min temperature, weather type)
  - orders.csv (cuisine, number of orders, total amount)
- Sidebar filters:
  - Weather type (Sunny / Rainy / Cloudy)
  - Date range
- Visualizations (Plotly):
  - 📈 Orders vs Max Temperature
  - 🌤 Total Orders by Weather Type
  - 🍲 Cuisine Popularity by Weather
- Metric cards for total orders, rainy-day orders, sunny-day orders.

## How to Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/dashboard.py