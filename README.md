# nasa-high-altitude-research 🚀
Raspberry Pi camera logger &amp; radio telemetry setup for the NASA High Altitude Research air balloon payload.

## 🛠️ Key Features & Engineering Highlights
* **Automated Boot Execution:** Configured via Linux systemctl services to launch startup application firmware and Python scripts instantly upon power-up.
* **Robust Video Logging:** Utilizes OpenCV to capture and save continuous 5-minute MP4 video segments at 640x480 resolution, optimized for a 16-35 GB SD card storage ceiling.
* **Terminal Control:** Implements raw terminal configuration libraries termios, tty, and select to capture instant single-key interrupts without requiring standard newline inputs.
* **Resource Management:** Utilizes structured python exception handling try and finally to safely release hardware handles and terminate input streams cleanly during unexpected system states.

## 🧰 Tech Stack & Hardware
* **Hardware:** Raspberry Pi 4 B+, RFD 900us-x Telemetry Antennas, ESP32 microcontrollers
* **Languages:** Python, C++
* **Libraries & Tools:** OpenCV, Linux, HardwareSerial, Git/GitHub Actions
