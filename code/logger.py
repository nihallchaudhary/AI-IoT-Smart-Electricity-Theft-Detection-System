import serial
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------
# SETTINGS
# -------------------------------------------------
PORT = 'COM5'
BAUD = 115200

# -------------------------------------------------
# LOAD CSV DATA
# -------------------------------------------------
reference_df = pd.read_csv("sensor_readings.csv")

# -------------------------------------------------
# REFERENCE VALUES
# -------------------------------------------------
ref_voltage = reference_df["Line Voltage (V)"].mean()

print("\n========== REFERENCE DATA ==========")
print(f"Reference Voltage : {ref_voltage:.2f} V")

# -------------------------------------------------
# SERIAL CONNECTION
# -------------------------------------------------
ser = serial.Serial(PORT, BAUD)

# -------------------------------------------------
# GRAPH STORAGE
# -------------------------------------------------
line_power_graph = []
reported_power_graph = []

print("\nListening to Live Sensor Data...\n")

try:

    while True:

        line = ser.readline().decode(
            'utf-8',
            errors='ignore'
        ).strip()

        print(line)

        # -------------------------------------------------
        # READ SENSOR VALUES
        # -------------------------------------------------
        if "LINE VOLTAGE" in line:

            live_voltage = float(
                line.split(":")[1]
                .replace("V", "")
                .strip()
            )

        elif "LINE CURRENT" in line:

            live_line_current = float(
                line.split(":")[1]
                .replace("A", "")
                .strip()
            )

        elif "SINGLE BULB BRANCH" in line:

            live_single = float(
                line.split(":")[1]
                .replace("A", "")
                .strip()
            )

        elif "SERIES BULB BRANCH" in line:

            live_series = float(
                line.split(":")[1]
                .replace("A", "")
                .strip()
            )

            # -------------------------------------------------
            # POWER CALCULATIONS
            # -------------------------------------------------
            live_line_power = (
                live_voltage *
                live_line_current
            )

            live_reported_power = (
                live_voltage *
                (live_single + live_series)
            )

            # -------------------------------------------------
            # IGNORE INVALID DATA
            # -------------------------------------------------
            if live_line_power <= 1:

                print(
                    "\nWaiting for valid readings...\n"
                )

                continue

            # -------------------------------------------------
            # SMART LOAD DETECTION
            # -------------------------------------------------
            if live_reported_power < 100:

                load_condition = "ONE BULB"

                expected_power = 70

            elif live_reported_power < 180:

                load_condition = "TWO BULBS"

                expected_power = 140

            else:

                load_condition = "FULL LOAD"

                expected_power = 210

            # -------------------------------------------------
            # LOSS CALCULATION
            # -------------------------------------------------
            live_loss = (
                live_line_power -
                live_reported_power
            )

            live_loss_percent = (
                live_loss /
                live_line_power
            ) * 100

            # -------------------------------------------------
            # DEVIATION
            # -------------------------------------------------
            deviation = abs(
                live_reported_power -
                expected_power
            )

            deviation_percent = (
                deviation /
                expected_power
            ) * 100

            # -------------------------------------------------
            # THEFT SCORE
            # -------------------------------------------------
            theft_score = 0
            culprit_house = "NONE"

            # Rule 1
            # Large hidden power
            if live_loss_percent > 25:
                theft_score += 50

            # Rule 2
            # Abnormal deviation
            if deviation_percent > 35:
                theft_score += 30

            # Rule 3
            # Current mismatch
            expected_current = (
                live_single +
                live_series
            )

            current_difference = (
                live_line_current -
                expected_current
            )

            if current_difference > 0.20:
                theft_score += 20

            # -------------------------------------------------
            # HOUSE THEFT IDENTIFICATION
            # -------------------------------------------------

            # House 1 = SINGLE BULB BRANCH
            # House 2 = SERIES BULB BRANCH

            single_power = (
                live_voltage *
                live_single
            )

            series_power = (
                live_voltage *
                live_series
            )

            expected_single_power = 70
            expected_series_power = 140

            single_deviation = abs(
                single_power -
                expected_single_power
            )

            series_deviation = abs(
                series_power -
                expected_series_power
            )

            # -------------------------------------------------
            # IDENTIFY HOUSE ONLY IF SUSPICIOUS
            # -------------------------------------------------
            if theft_score >= 30:

                if single_deviation > series_deviation:

                    culprit_house = "HOUSE 1"

                elif series_deviation > single_deviation:

                    culprit_house = "HOUSE 2"

                else:

                    culprit_house = "UNKNOWN"

            else:

                culprit_house = "NONE"

            # -------------------------------------------------
            # OUTPUT
            # -------------------------------------------------
            print(
                "\n========== LIVE ANALYSIS =========="
            )

            print(
                f"Load Condition         : "
                f"{load_condition}"
            )

            print(
                f"Live Line Power        : "
                f"{live_line_power:.2f} W"
            )

            print(
                f"Reported Branch Power  : "
                f"{live_reported_power:.2f} W"
            )

            print(
                f"Expected Power         : "
                f"{expected_power:.2f} W"
            )

            print(
                f"Power Loss             : "
                f"{live_loss:.2f} W"
            )

            print(
                f"Loss Percentage        : "
                f"{live_loss_percent:.2f}%"
            )

            print(
                f"Deviation Percentage   : "
                f"{deviation_percent:.2f}%"
            )

            print(
                f"Culprit House          : "
                f"{culprit_house}"
            )

            print(
                f"\nTheft Probability Score : "
                f"{theft_score}%"
            )

            # -------------------------------------------------
            # FINAL STATUS
            # -------------------------------------------------
            if theft_score >= 60:

                print(
                    "⚠️ ELECTRICITY THEFT DETECTED"
                )

                print(
                    f"🚨 Theft Suspected In : "
                    f"{culprit_house}"
                )

            elif theft_score >= 30:

                print(
                    "🟡 SUSPICIOUS ACTIVITY"
                )

                print(
                    f"Possible Suspicious House : "
                    f"{culprit_house}"
                )

            else:

                print(
                    "✅ SYSTEM NORMAL"
                )

            print(
                "===================================\n"
            )

            # -------------------------------------------------
            # STORE GRAPH DATA
            # -------------------------------------------------
            line_power_graph.append(
                live_line_power
            )

            reported_power_graph.append(
                live_reported_power
            )

except KeyboardInterrupt:

    print("\nProgram Stopped")

    ser.close()

    # -------------------------------------------------
    # GRAPH
    # -------------------------------------------------
    plt.figure(figsize=(10, 5))

    plt.plot(
        line_power_graph,
        label="Live Line Power"
    )

    plt.plot(
        reported_power_graph,
        label="Reported Branch Power"
    )

    plt.xlabel("Reading Number")

    plt.ylabel("Power (W)")

    plt.title(
        "Electricity Theft Detection System"
    )

    plt.legend()

    plt.grid()

    plt.show()