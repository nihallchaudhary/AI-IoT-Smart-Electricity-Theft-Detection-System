# AI-Based Electricity Theft Detection System

An IoT-enabled smart electricity theft detection system developed using ESP32, Python, and current/voltage sensors for real-time monitoring and anomaly detection in power distribution systems.

---

# Overview

This project detects abnormal electricity consumption and possible power theft by comparing actual line power with reported branch power in real time.

The system uses:
- ESP32 microcontroller
- SCT013 current sensor
- ACS712 current sensor
- ZMPT101B voltage sensor
- Python for live monitoring and data analysis

The project performs:
- Real-time power monitoring
- Theft probability analysis
- Power-loss calculation
- Suspicious house identification
- Live visualization and logging

---

# Features

- Real-time voltage and current monitoring
- Live serial communication using ESP32
- Smart theft probability scoring
- House-level theft identification
- Power-loss and deviation analysis
- Automatic suspicious activity detection
- Data visualization using Matplotlib
- CSV and Excel dataset support

---

# Hardware Components

- ESP32
- SCT013 Current Sensor
- ACS712 Current Sensor
- ZMPT101B Voltage Sensor
- Relay Module
- Distribution Meter Prototype
- Pole Meter Prototype
- Home Meter Prototype

---

# Software Used

- Python
- Arduino IDE
- Pandas
- NumPy
- Matplotlib
- PySerial
- Jupyter Notebook

---

# System Workflow

![Workflow](images/system_workflow.png)

---

# Network Architecture

![Architecture](images/network_architecture.png)

---

# Working Principle

1. Voltage and current sensors collect live electrical data.
2. ESP32 processes and transmits sensor readings.
3. Python receives live serial data from ESP32.
4. Power consumption is analyzed continuously.
5. The system compares actual line power with reported branch power.
6. Power loss and abnormal deviations are calculated.
7. Theft probability score is generated.
8. Suspicious houses are identified automatically.

---

# Folder Structure

```bash
AI_Electricity_Theft_Detection_System/
│
├── code
│   ├── logger.py
│   ├── smart_meter_esp32.ino
│   └── analysis_notebook.ipynb
│
├── data
│   ├── sensor_readings.csv
│   ├── live_sensor_logs.txt
│   └── theft_detection_dataset.xlsx
│
├── images
│   ├── network_architecture.jpg
│   └── system_workflow.png
│
├── videos
│   └── prototype_demo.mp4
│
├── results
│   ├── power_graph.png
│   └── theft_detected_output.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Installation

Install required Python libraries:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pandas numpy matplotlib pyserial openpyxl
```

---

# Run the Project

Run Python monitoring script:

```bash
python code/logger.py
```

Upload ESP32 firmware using Arduino IDE:

```bash
code/smart_meter_esp32.ino
```

---

# Detection Logic

The system detects electricity theft using:

- Power-loss percentage
- Current mismatch analysis
- Expected load comparison
- Branch deviation analysis
- Theft probability scoring

Theft conditions:
- High power loss
- Abnormal current deviation
- Unexpected load behavior

---

# Sample Output

The system provides:
- Live line power
- Reported branch power
- Loss percentage
- Theft probability score
- Suspicious house detection
- Real-time monitoring graphs

---

# Applications

- Smart Grid Monitoring
- Utility Power Monitoring
- Smart Metering Systems
- Electricity Theft Prevention
- Energy Consumption Analysis
- Industrial Power Monitoring

---

# Future Improvements

- Machine Learning-based prediction
- Cloud dashboard integration
- Mobile application alerts
- GSM/WiFi notification system
- Real-time utility server integration
- Smart mesh meter communication

---

# Author

Nihal Chaudhary  
B.Tech Electrical Engineering  
National Institute of Technology Delhi

---

# License

This project is developed for educational and research purposes.
