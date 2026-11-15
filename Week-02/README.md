During Week 2 of my GreenTech Environmental System project, I expanded my Python greenhouse simulator by developing a basic environmental data collection and visualization system.

The goal was to learn how environmental measurements can be collected, stored, analyzed, and displayed using Python.

Objectives

Learn how to work with CSV files.

Generate simulated environmental measurements.

Store measurements with timestamps.

Calculate average environmental conditions.

Create graphs using Matplotlib.

Prepare for future integration with physical sensors.

Files Created

File

Description

data_logger.py

Generates and saves simulated environmental readings.

dashboard.py

Reads environmental data, calculates averages, and creates graphs.

greenhouse_data.csv

Stores 24 simulated environmental readings.

Environmental Measurements

The program generates three types of environmental measurements:

Temperature: Simulated in degrees Celsius.

Humidity: Simulated as a percentage.

Soil Moisture: Simulated as a percentage.

Each measurement includes a timestamp.

Note: All measurements in Week 2 are randomly generated for programming practice. They are not actual sensor readings.

Python Technologies Used

CSV: Used to store environmental measurements in a structured file.

Random: Used to generate simulated environmental readings.

Datetime: Used to create timestamps.

Matplotlib: Used to visualize environmental data.

Python: Used to process and analyze the measurements.

Data Analysis

The dashboard reads the CSV file and calculates:

Average temperature.

Average humidity.

Average soil moisture.

It also generates three graphs showing how each environmental measurement changes across the 24 simulated readings.

Skills Learned

During Week 2, I practiced:

Reading and writing CSV files.

Working with Python libraries.

Generating simulated data.

Using timestamps.

Performing basic statistical calculations.

Creating data visualizations.

Organizing a Python project.

Challenges and Learning

This week helped me understand how environmental data can be organized and analyzed using Python.

I also learned how graphs can make numerical data easier to understand and how data logging will be important when I eventually connect physical sensors to the system.

Future Improvements

In future weeks, I plan to:

Connect an ESP32 microcontroller.

Collect real temperature, humidity, and soil moisture readings.

Replace simulated measurements with actual sensor data.

Develop a live environmental monitoring dashboard.

Use collected data for a controlled automated-versus-manual watering experiment.
