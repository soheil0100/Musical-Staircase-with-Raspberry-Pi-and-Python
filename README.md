# 🎹 Piano Stairs with Raspberry Pi  
 
This project is a **piano staircase** built using infrared obstacle sensors and a Raspberry Pi.  
When a person steps on a stair, the corresponding sensor is triggered, and the Raspberry Pi plays the assigned musical note through a speaker.  

---

## ⚙️ Components Used  
- **Raspberry Pi** (any model with available GPIO pins)  
- **5 Infrared Obstacle Detection Sensors (IR sensors)**  
- **Speaker connected to Raspberry Pi**  
- **5 physical stairs (real or simulated)**  
- Jumper wires and breadboard for wiring  
 
---

## 🎶 How It Works  
1. Each infrared sensor is placed in front of a stair.  
2. When someone steps on the stair or passes in front of the sensor, the sensor output changes.  
3. The Raspberry Pi receives the signal and plays the corresponding note (Do, Re, Mi, Fa, Sol).  
4. Each stair acts as a piano key.  

---

## 🖥️ Software Setup  
1. Prepare the Raspberry Pi with **Raspberry Pi OS**.  
2. Install required libraries (e.g., `pygame` for sound playback):  
   ```bash
   sudo apt update
   sudo apt install python3-pygame
   ```  
3. Clone the project repository:  
   ```bash
   git clone https://github.com/YourUsername/piano-stairs.git
   cd piano-stairs
   ```  
4. Run the main script:  
   ```bash
   python3 piano_stairs.py
   ```  

---

## 📁 Project Structure  
```
piano-stairs/
│── piano_stairs.py   # Main code
│── sounds/           # Sound files for notes
│── README.md         # Project description
```

---

## 🎯 Features  
- Fun simulation of a piano using stairs  
- Interactive experience for kids and adults  
- Easy to expand with more sensors for extra notes  
- Useful for educational, artistic, and entertainment projects  

---

## 🚀 Future Improvements  
- Add LEDs that light up when notes are played  
- Use multiple speakers for stereo effects  
- Wireless version using Arduino + communication modules  

---

## 👥 Authors

Developed collaboratively by:

- Soheil Ahmadi
- Omid Menbari
