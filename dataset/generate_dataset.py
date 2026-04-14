"""
Generate synthetic solar power dataset with realistic values.
Based on solar radiative physics and panel characteristics.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_solar_power_dataset(output_path='solar_power_2017.csv'):
    """
    Generate synthetic solar power dataset.

    Solar power output depends on:
    - GHI (Global Horizontal Irradiance): W/m²
    - Temperature: Affects panel efficiency (typically -0.5%/°C)
    - Hour: Determines sun elevation angle
    - Surface Albedo
    - Wind Speed: Affects panel temperature
    """

    # Initialize lists to store data
    data = []

    # Generate data for entire year 2017
    start_date = datetime(2017, 1, 1)
    end_date = datetime(2017, 12, 31, 23, 45)
    current_date = start_date

    # Solar panel parameters
    panel_efficiency_25c = 0.18  # 18% efficiency at 25°C
    temp_coefficient = -0.0045   # -0.45% per °C (typical for silicon panels)
    rated_power = 5000            # 5 kW system

    while current_date <= end_date:
        year = current_date.year
        month = current_date.month
        day = current_date.day
        hour = current_date.hour
        minute = current_date.minute

        # Calculate day of year for solar position
        day_of_year = (current_date - datetime(year, 1, 1)).days + 1

        # Solar declination (angle of sun relative to equator)
        declination = 23.45 * np.sin(np.radians(360 * (day_of_year - 81) / 365))

        # Hour angle (position of sun east-west, 0 at noon, -15° per hour)
        hour_angle = 15 * (hour + minute / 60 - 12)

        # Latitude (example: 40° N, mid-US)
        latitude = 40

        # Calculate solar elevation angle
        sin_elevation = (np.sin(np.radians(latitude)) * np.sin(np.radians(declination)) +
                        np.cos(np.radians(latitude)) * np.cos(np.radians(declination)) *
                        np.cos(np.radians(hour_angle)))

        elevation_angle = np.degrees(np.arcsin(np.clip(sin_elevation, -1, 1)))

        # Base temperature (realistic seasonal variation)
        # Winter: -5 to 5°C, Spring: 5 to 20°C, Summer: 20 to 35°C, Fall: 5 to 20°C
        base_temp = 15 + 15 * np.sin(np.radians(360 * day_of_year / 365)) + np.random.normal(0, 2)

        # GHI varies with sun position and atmospheric conditions
        # Peak GHI ~1000 W/m² on clear summer day
        if elevation_angle > 0:
            # Clear sky model - simplified Kasten-Czeplak
            air_mass = 1 / (np.cos(np.radians(90 - elevation_angle)) + 0.50572 * (96.07995 - (90 - elevation_angle))**-1.6364)
            ghi_clear_sky = 910 * np.sin(np.radians(elevation_angle)) - 30 * (air_mass - 1)
            ghi_clear_sky = max(0, ghi_clear_sky)

            # Add cloud variability (0.3 to 1.0 factor)
            cloud_factor = np.random.beta(2.5, 2) * 0.7 + 0.3  # Beta distribution for cloud cover
            ghi = ghi_clear_sky * cloud_factor
        else:
            ghi = 0

        # Add some realistic noise
        ghi = max(0, ghi + np.random.normal(0, 20))

        # DHI and DNI (simplified relationships)
        if elevation_angle > 0:
            dni = ghi / np.sin(np.radians(elevation_angle)) * 0.85 if elevation_angle > 5 else 0
            dhi = ghi * (1 - 0.75 * np.sin(np.radians(elevation_angle)))
        else:
            dni = 0
            dhi = 0

        ghi = max(0, min(1200, ghi))  # Cap at realistic maximum
        dni = max(0, min(1200, dni))
        dhi = max(0, min(ghi, dhi))

        # Temperature affects panel efficiency
        panel_temp = base_temp + 20 * (ghi / 800)  # Panel heats up in sunlight

        # Calculate power output
        # P = GHI × Panel Area × Efficiency
        # Efficiency varies with temperature: η = η₀ × (1 + γ × (T - 25))
        panel_area = 25  # m², ~5kW system
        efficiency = panel_efficiency_25c * (1 + temp_coefficient * (panel_temp - 25))
        efficiency = max(0.05, efficiency)  # Minimum efficiency

        power_output = ghi * panel_area * efficiency  # Watts
        power_output = max(0, power_output)

        # Other meteorological variables
        clearsky_ghi = ghi_clear_sky if elevation_angle > 0 else 0
        clearsky_dhi = dhi  # Simplified
        clearsky_dni = dni if elevation_angle > 0 else 0
        dew_point = base_temp - (100 - 60) / 5  # Simplified
        relative_humidity = 50 + 30 * np.sin(np.radians(360 * day_of_year / 365))
        solar_zenith_angle = 90 - elevation_angle
        surface_albedo = 0.12 + 0.05 * np.sin(np.radians(360 * day_of_year / 365))  # Varies with season
        pressure = 1013 - 0.1 * elevation_angle  # Crude approximation
        wind_speed = abs(np.random.normal(3, 1.5))

        data.append({
            'Year': year,
            'Month': month,
            'Day': day,
            'Hour': hour,
            'Minute': minute,
            'Temperature': round(base_temp, 2),
            'Clearsky_DHI': round(clearsky_dhi, 2),
            'Clearsky_DNI': round(clearsky_dni, 2),
            'Clearsky_GHI': round(clearsky_ghi, 2),
            'Dew_Point': round(dew_point, 2),
            'DHI': round(dhi, 2),
            'DNI': round(dni, 2),
            'GHI': round(ghi, 2),
            'Relative_Humidity': round(relative_humidity, 2),
            'Solar_Zenith_Angle': round(solar_zenith_angle, 2),
            'Surface_Albedo': round(surface_albedo, 4),
            'Pressure': round(pressure, 2),
            'Wind_Speed': round(wind_speed, 2),
            'Power_Output': round(power_output, 2)  # Target variable in Watts
        })

        current_date += timedelta(minutes=15)

    # Create DataFrame and save
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)
    print(f"Dataset generated: {output_path}")
    print(f"Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nFirst few rows:")
    print(df.head())
    print(f"\nStatistics:")
    print(df[['GHI', 'Temperature', 'Power_Output']].describe())

    return df

if __name__ == "__main__":
    generate_solar_power_dataset()
