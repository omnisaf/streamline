s**Bruxism / Jaw-Motion Detection (Motion-Based)**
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

blood pressure -> mit
"Bioimpedence Sensors" -> as a ring, or a wristband, blood pressure for tiny ML

---------
[Bruxism: Teeth Grinding Time-Series Episode Detection Through Wearable Sensors](https://ieeexplore.ieee.org/document/10782961)
The concept of giving detection and awareness to unconscious behaviours to help prevent them is called **biofeedback**. 
This Paper gives far more detail about the data collection and analysis in general;
-front centre of jaw chosen as sensor location because furthest from "instantaneous centre of rotation" and should have the highest acceleration to detect 
-axis shown and defined (fig 1)
-5 different stages / positions of data (5 x 2 for grinding vs not grinding) 
-27 statistical features extracted per window (12 time domain features vs 15 freq domain features)
-found it difficult to differentiate between rolling over and grinding, both include "periods of high variance"
-paper discusses how it found success using the "8th root of variance" as the classifier over some frequency features, not sure what that means 
-did not really discuss much about the choice of a fine decision tree as the learning model (used matlab) 
-key point in conclusion: we can only really detect the grinding aspect of bruxism, the clenching aspect is difficult because of the lack of motion (thought; larger window size?)

-------
Similar Papers:
[# Neck Health Detection System with TinyML MCU](https://ieeexplore.ieee.org/document/11208015)

-----------
[Smart Physiotherapy: Monitoring Distal Carpal Kinematics Using TinyML](https://ieeexplore.ieee.org/document/10872021) 
Discusses more in detail the physical setup of the microcontroller, the wearable wrist band designed, the setup of the IMU and the pins they connected to the micro 
Discusses how a "Random Forest" model was initially chosen but decision tree was chosen after to avoid overfitting despite accuracy score
![[Screenshot 2025-12-16 at 11.54.54 AM.png]]
*Discusses the fact that Gyroscope and Accelerometer have different sampling rates*?
![[Screenshot 2025-12-16 at 11.48.59 AM.png]]

-----

[ A Compact Dual-IMU Fall Detection Model for TinyML Deployment at Low Sampling Rates](https://ieeexplore.ieee.org/document/11142208)
Focuses: dual IMU approach, Sampling rates 
Very insightful related work section!
model architecture section is pretty insightful
![[Screenshot 2025-12-16 at 10.45.34 AM.png]]
![[Screenshot 2025-12-16 at 10.57.45 AM.png]]
____


Key takeaways / Considerations:
1. Data: 
- Deciding on optimal IMU location for user feasibility and comfort + for optimal data collection 
- dual IMU may provide better results, multiple approaches can be tested and scored. however dual IMU is said to help capture "full body dynamics", in contexts of "gait analysis, rehabilitation monitoring, or detailed activity classification" so perhaps unnecessary for bruxism analysis
- sampling rate
- Data Acquisition; for something like bruxism, data *could* be collected myself (not jaw clenching, chewing, rest vs clenching and grinding) the concern is that perhaps the the signals / data for purposely clenching or grinding is different then those with the condition doing it unintentionally.  
- choosing time domain features and freq domain features of the data 
- needing to use a filter on the data perhaps (cough detection system)
- choosing what data to use/analyze from the accelerometer (angular velocity, xyz position, ect) 

2. ML Models:
- TensorFlow open source library commonly used
- matlab aswell
- need to learn more about model architecture (1D-CNN, 2D-CNN) and which would suit the data being collected 

3. Performance results:
- Accuracy
- Precision 
- Recall
- F1-Score
- Confusion matrices
- Resource Benchmarks: Flash, Ram, Inference time