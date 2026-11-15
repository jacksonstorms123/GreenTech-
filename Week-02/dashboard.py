import csv
import matplotlib.pyplot as plt

times = []
temperatures = []
humidity = []
soil_moisture = []

# Read the CSV file
with open("greenhouse_data.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        times.append(row["Time"])
        temperatures.append(float(row["Temperature"]))
        humidity.append(float(row["Humidity"]))
        soil_moisture.append(float(row["Soil Moisture"]))

# Calculate averages
print("Average Temperature:", round(sum(temperatures) / len(temperatures), 2))
print("Average Humidity:", round(sum(humidity) / len(humidity), 2))
print("Average Soil Moisture:", round(sum(soil_moisture) / len(soil_moisture), 2))

# Create three graphs
fig, axes = plt.subplots(3, 1, figsize=(11, 9))

axes[0].plot(times, temperatures, marker="o")
axes[0].set_title("Temperature")
axes[0].set_ylabel("Degrees C")

axes[1].plot(times, humidity, marker="o")
axes[1].set_title("Humidity")
axes[1].set_ylabel("Percent")

axes[2].plot(times, soil_moisture, marker="o")
axes[2].set_title("Soil Moisture")
axes[2].set_ylabel("Percent")

for ax in axes:
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True)

plt.tight_layout()
plt.show()
