1.  **Sleep Position Detection Using IMU**
**Sensor:**
- Single **IMU** (accelerometer + gyro), placed on:
    - chest (best)
    - abdomen
    - shirt pocket or wearable strap

**What the device detects:**
- **supine** (on back)
- **prone** (on stomach)
- **left side**
- **right side**

**clinical significance:**
- Sleep apnea severity changes _dramatically_ with position
- Doctors often recommend positional therapy
- Existing devices require cloud processing or are expensive
- TinyML version = cheap, private, energy-efficient

**Raw method outline:**
1. Collect IMU data for 4 positions (few minutes each).
2. Sliding windows: 1–3 seconds.
3. Extract features:
    - mean / variance (gravity vector)
    - orientation angles (tilt, roll, pitch)
4. TinyML model:
    - MLP (10–20 neurons)
    - or decision tree (very tiny footprint)
5. Deploy on ESP32-S3 / H2 or Nano 33 BLE Sense using Edge Impulse.

**Novelty:**  
Most research uses smartphones, not MCUs. Almost no one does **on-device inference** with a low-power wearable.
High feasibility (5/5)

-----------------------------------------------------

2. Muscle Fatigue Detection via TinyML on EMG
**Sensor:**
- EMG electrodes (MyoWare, Grove EMG, DIY analog front-end)

**Goal:**  
Detect **muscle fatigue** during repeated movements.  
Labels:
- fresh
- normal fatigue
- high fatigue

**Signal characteristics:**  
As fatigue increases:

- EMG **amplitude increases** slightly
- EMG **median frequency decreases** (shifts downward)
- You can compute:
    - RMS
    - zero-crossing rate
    - MAV (mean abs value)
    - Median Frequency (simple FFT)

**TinyML model:**
- 1D CNN mini
- Or a tiny MLP with extracted features

**Applications:**
- sports
- physiotherapy
- remote rehab
- grip endurance measurement

**Novelty:**  
Lots of EMG ML online, but almost zero **TinyML EMG fatigue detectors** on small microcontrollers.

**Feasibility:** 4/5
Slightly harder because EMG needs amplification/clean signals.

-----------------------------------------------------

3. **Pre-Fall Micro-Instability Detection (Preventive Fall Detection)**

**Sensor:**
- Waist-mounted IMU
- Could also try thigh, ankle, or chest

**Behavior detected:**
- Loss of balance
- Stumbles
- Slip initiation
- Lateral sway
- “Micro-instability events” (subtle precursors to falling)

**novelty:**  
Existing fall detection only detects **actual falls**
somewhat ties in with the research of my last co-op, in optimizing the health of elders in care environments
Micro-instability is _almost unstudied_, especially at the TinyML scale.

**Pipeline:**
1. Record IMU during:
    - normal walking
    - sudden stops
    - slips on low-friction floor
    - leaning too far
2. Extract features like:
    - jerk (derivative of acceleration)
    - sway variance
    - step time irregularity
3. Classify:
    - stable movement
    - unstable movement
    - imminent fall

**Applications:**
- elderly monitoring
- Parkinson’s
- post-surgery orthopedic patients

**Feasibility:** 3/5
Moderate difficulty due to dataset collection & labeling

-----------------------------------------------------

4. **Bruxism / Jaw-Motion Detection (Motion-Based)**

**Sensor:**
- Small accelerometer or a bone-conduction vibration sensor near the jaw / ear
- Could be placed in:
    - temple band
    - behind ear (like hearing-aid)
    - mask strap

**Detectable patterns:**
- teeth grinding
- chewing
- talking
- resting

**Why it’s new:**  
Most devices use **microphones**, which have privacy issues.  
You propose a **non-audio** method → super novel.

**Processing:**
- Extract short vibration bursts
- RMS / peaks / entropy
- Simple MLP or CNN
 4/5 feasibility

-----------------------------------------------------

My ADHD one:

## **Problem:**

Many ADHD stims are unconscious (face touching, lip picking, lip biting, nail picking). Can happen alot more on days of high stress or during intense focus / flow state / deep work
Goal = awareness → behavior reduction
also being able to view if overall the amount of the recorded stim is trending downwards is important for consistent positive feedback to contiously stop the habit. Thus a system that can detect when the habit is being done and send a reminder alert to not do it / track the overall number of times it was done can be very helpful

## publishing feasability:

- No existing low-cost wearable stim-awareness system
    
- Most ADHD wearables focus on focus tracking, not _behavioral stims_
    
- It's a novel application of TinyML + IMU + on-device classification
    
- It addresses a mental health accessibility gap
    
- It avoids cameras (privacy) and is lightweight
    

---

### **1. Face Touching (hand → face)**

Sensors that work:

- Wrist IMU
    
- Proximity (IR) on wrist
    
- Distance via ultra-low-power ToF
    

Features:

- IMU orientation + upward arm movement
    
- speed + trajectory
    
- proximity sensors detect near-face range
    

### **2. Lip Picking / Lip Biting**

Sensors that work:

- Small accelerometer near jaw (glasses, ear, or mask strap)
    
- Bone conduction vibration (cheap MEMS mic used as vibration pickup)
    

Explainability:

- Lip bites create repeatable jaw muscle micro-movements
    
- Lip picking produces small, rapid fingertip-to-lip contact impulses
    
- Jaw accelerations have unique signatures
    

### **3. Differentiation**

Classes:

- hand→face (touching)
    
- lip picking
    
- lip biting
    
- rest
    
- normal gestures (filtering false positives)
    

This is fully doable on TinyML.

---
### **Hardware options:**

Option A: **One wrist IMU + one jaw IMU**

- ESP32-H2 + 2 IMU sensors
    
- Lightweight, low power
    

Option B: **Glasses with IMU near nose bridge or ear**

- Detects jaw + hand proximity
    

Option C: **Neck-mounted accelerometer strip**

- Very sensitive to jaw movement
    

---

### **Input Window:**

200–500 ms sliding window

### **Features:**

- RMS
    
- variance
    
- spectral centroid
    
- entropy
    
- peak count
    
- zero-crossing rate
    

### **Output Classes:**

1. face touch
    
2. lip picking
    
3. lip biting
    
4. other stims
    
5. normal motion
    

### **Model Type:**

- MLP 1–2 layers (tiny footprint)
    
- 1D CNN (10–20 KB)
    
- or Microsoft **EdgeML ProtoNN** (1–5 KB model!)
    

---


When stim detected →

- smartwatch vibration
    
- subtle LED flash
    
- phone notification
    
- log event to app/local storage
    

Behavior shaping:

- get **awareness in the moment**
    
- track stims/day for reduction trends
    
- Could visualize triggers (time of day, stress patterns)


---

**Novelty:**

- No existing ADHD stim-awareness wearable with on-device ML
    
- Addressed literature gap: "behavioral health monitoring via motion-based TinyML"
    
- behavior categories are completely new

