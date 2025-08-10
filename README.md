# Gestures-Based Home Automation System with ESP32-CAM, MediaPipe & Firebase

## 📌 Overview
This project was done as part of UG semester course "INSTRUMENTATION & MEASUREMENTS (MTS-336)".  
The project implements a **real-time gesture recognition system** using the **ESP32-CAM**, **MediaPipe**, and **Firebase Realtime Database**.  

- The ESP32-CAM captures image frames, the laptop processes them using MediaPipe for gesture recognition, and recognized gestures are sent to Firebase, from where the ESP32 retrieves them to control appliances accordingly.
- A **Single Board Computer (SBC)** such as a Raspberry Pi can be used to run MediaPipe directly, eliminating the need for a separate laptop.
- Since the system uses **Firebase**, it is **not limited to a local network (LAN)** and can operate over the internet, allowing communication from anywhere.  
- The **Firebase Realtime Database** enables data synchronization within **milliseconds** across devices, ensuring smooth response. 

## 💡 Motivation
This system provides a seamless and interactive experience for home automation.  
It can serve as an **assistive technology** for blind individuals with limited mobility or physical impairments, enabling them to control home appliances through simple and intuitive hand gestures.

<br>

![Image 1](Gesture%20Recognition%20Based%20Home%20Automation.png)  

<br>

![Image 2](Realtime%20Database.png)

---

## Recognized Gestures & Mappings
| Gesture          |  Action |
|------------------|------------|
| 👍 Thumb Up       | Turn ON appliance 1 |
| 👎 Thumb Down     | Turn OFF appliance 1 |
| ✌️ Victory Sign   | Turn ON appliance 2 |
| 🤟 I Love You     | Turn OFF appliance 2 |
| ✊ Closed Fist    | Turn ON appliance 3 |
| 🖐️ Open Palm     | Turn OFF appliance 3 |
| ❓ Unknown Gesture| Blink LEDs / sound buzzer|

---
### 🔥Firebase Setup
1. Create a Firebase project in the [Firebase Console](https://console.firebase.google.com/).
2. Setup & enable the **Realtime Database**.
3. Get the database URL and credentials.
