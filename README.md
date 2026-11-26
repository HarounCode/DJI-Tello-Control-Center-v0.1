# 🚁 DJI Tello Control Center

### Desktop Application for DJI Tello Drone Control

**DJI Tello Control Center** is a Python-based desktop application designed to provide a graphical environment for interacting with and monitoring a DJI Tello drone.

The project aims to bring together essential drone control operations and flight information within a single interface, offering a structured and accessible way to interact with the drone from a computer.

Built with Python and Tkinter, the application follows a modular architecture that separates drone communication, telemetry retrieval, interface management and application initialization.

This project is part of a personal software development initiative focused on Python programming, graphical application development, hardware communication and modular software architecture.

---

## ✨ Features

### 🚁 Drone Control

The application integrates several basic flight-control operations through the `djitellopy` library.

Available commands include:

- Connect to the DJI Tello.
- Take off.
- Land.
- Emergency stop.
- Move forward and backward.
- Move left and right.
- Ascend and descend.
- Rotate clockwise and counterclockwise.

### 📊 Real-Time Drone Information

The application includes an information panel designed to display important drone telemetry.

Available information includes:

| Parameter | Description |
|---|---|
| 🔋 Battery | Current battery level |
| 📶 Wi-Fi | Wireless signal quality |
| 📏 Altitude | Current flight altitude |
| 🚀 Speed | Reported drone speed |
| 🌡️ Temperature | Drone temperature |
| 🛰️ Maximum height | Configured height reference |
| 📡 Connection status | Connection state |
| ⏱️ Flight time | Flight duration |

The interface periodically refreshes the displayed information.

### 🖥️ Graphical User Interface

The application uses **Tkinter** to provide a desktop interface.

Its interface is organized into several sections:

- Application header.
- Video display placeholder.
- Drone information dashboard.
- Flight control panel.
- Speed indicator and progress bar.

The interface uses a dark visual theme with blue accents to create a modern control-dashboard appearance.

### 📷 Video Display

The interface includes a dedicated area intended for displaying the drone's camera feed.

Video streaming integration is planned as part of the application's development.

### 📘 User Documentation

The project also includes a user manual generated in Markdown format.

It covers the application overview, connection procedure, controls, drone information, safety recommendations and basic troubleshooting.

---

## 🏗️ Project Architecture

The application is organized into multiple Python modules to separate responsibilities and improve code organization.

| File | Responsibility |
|---|---|
| `main_tello.py` | Application entry point and module imports |
| `drone.py` | Drone connection and flight-control functions |
| `information_tello.py` | Drone telemetry and information retrieval |
| `interface_tello.py` | Graphical interface and dashboard |
| `notice_tello.py` | Generation of user documentation |

### Modular Design

Each module has a specific responsibility:

- **Drone module:** handles communication with the DJI Tello and exposes flight-control functions.
- **Information module:** retrieves telemetry such as battery level, altitude, temperature, speed and Wi-Fi signal quality.
- **Interface module:** builds the graphical dashboard and displays drone information.
- **Main module:** serves as the application's initialization point.
- **Documentation module:** generates the user manual.

This organization makes the project easier to understand, maintain and extend.

---

## 🛠️ Technologies & Dependencies

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| ttk | Interface widgets and progress indicators |
| djitellopy | DJI Tello communication |
| pathlib | File and path management |
| Markdown | User documentation |

---

## ⚙️ Requirements

Before running the application, make sure you have:

- Python installed.
- A compatible DJI Tello drone.
- A computer capable of connecting to the drone's Wi-Fi network.
- The required Python dependencies.

### Installation

Install the DJI Tello communication library:

```bash
pip install djitellopy
```

Tkinter is generally included with standard Python installations on Windows.

### Connection Procedure

1. Turn on the DJI Tello.
2. Connect your computer to the drone's Wi-Fi network.
3. Make sure the drone is ready to receive commands.
4. Launch the application from its entry point.

---

## ▶️ Running the Application

From the project directory, execute:

```bash
python main_tello.py
```

The application will initialize its modules and open the graphical interface.

---

## 🔒 Safety Considerations

DJI Tello Control Center is an independent educational and development project.

When operating the drone:

- Use the application only with a drone you own or are authorized to operate.
- Check the battery level before flight.
- Maintain a clear and suitable flight area.
- Respect local aviation regulations.
- Keep the drone within a safe operating environment.
- Be aware of the emergency landing and stopping procedures.

Always prioritize safe and responsible drone operation.

---

## 🚧 Development Status

**Version:** v0.1

This is an early development version.

Some interface elements and features are still under development. In particular, the current video display area is a placeholder, and the graphical flight-control buttons require further implementation and testing.

### Potential Future Improvements

- Complete integration of the live video stream.
- Fully functional graphical flight controls.
- Keyboard-based drone control.
- Improved connection-state management.
- Enhanced telemetry visualization.
- Better exception handling and connection recovery.
- Improved interface responsiveness.
- Configuration and customization options.

---

## 🎯 Project Objectives

The main objectives of this project are:

- Develop a modular Python desktop application.
- Explore communication with external hardware.
- Understand drone-control libraries and APIs.
- Practice graphical interface development with Tkinter.
- Retrieve and display telemetry information.
- Improve software organization and maintainability.

---

## 👨‍💻 Author

**Haroun Studio**

An independent software development project focused on Python, automation, hardware interaction and application development.

---

## ⚖️ Disclaimer

DJI Tello Control Center is an independent project and is not affiliated with, endorsed by or officially supported by DJI.

DJI and Tello are trademarks of their respective owners.

**DJI Tello Control Center — Connect. Control. Monitor.**
