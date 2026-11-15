import csv
import random
from datetime import datetime, timedelta

# Create 24 simulated environmental readings
with open("greenhouse_data.csv", "w", newline="") as file:

    writer = csv.writer(file)

    # CSV column headings
    writer.writerow([
        "Time",
        "Temperature",
        "Humidity",
        "Soil Moisture"
    ])

    start_time = datetime.now()

    for hour in range(24):

        temperature = round(random.uniform(18, 30), 1)
        humidity = round(random.uniform(35, 70), 1)
        soil_moisture = round(random.uniform(20, 65), 1)

        reading_time = start_time + timedelta(hours=hour)

        writer.writerow([
            reading_time.strftime("%Y-%m-%d %H:%M"),
            temperature,
            humidity,
            soil_moisture
        ])

print("24 environmental readings saved!")
