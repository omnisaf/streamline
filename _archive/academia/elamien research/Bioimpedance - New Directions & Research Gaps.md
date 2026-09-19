1) Muscle Fatigue 2) Lip Picking / Biting 
2) in general 'Signal-space feasibility study of bioimpedance for behavior-level classification under microcontroller constraints'

**EVAL-AD5933**
^^^^
Based on 

dry electrodes -> they might order wet ones 

half page description
project description
objective
why its important 
equipment i will / might use 

Bioimpedance measurement is basically:

1. Inject a small AC current
    
2. Measure resulting voltage
    
3. Compute complex impedance
    
4. Extract waveform features over time

## A. Electrical Architecture (How You Hook It Up)

There are two realistic paths for you:

### Option 1 — Use a dedicated AFE (Analog Front-End)

Examples:

- AD5940 (Analog Devices)
    
- AD5933 (simpler impedance converter)
    
- MAX30001 (bio-sensing)

These chips:

- Generate AC excitation
    
- Measure voltage response
    
- Perform DFT internally (in some cases)
    
- Output real + imaginary impedance over I2C/SPI

This is the **cleanest path for research**.

Then:

Microcontroller (ESP32, nRF52, STM32, etc.)  
↓  
SPI/I2C  
↓  
AFE  
↓  
Electrodes

That’s it.

---

### Option 2 — DIY Injection + ADC (Harder)

You:

- Generate sine wave via DAC
    
- Inject through resistor network
    
- Measure voltage via ADC
    
- Digitally demodulate
    

This is much more painful and unstable for first research.

Unless your prof specifically wants circuit design novelty, use an AFE.

---

## B. Electrode Configuration (This Matters a Lot)

Two modes:

### 1. Two-electrode system

Same electrodes inject and measure.  
Simpler.  
More error-prone.

### 2. Four-electrode (tetrapolar)

Two inject current.  
Two measure voltage.

This reduces:

- Skin-electrode impedance effects
    
- Contact variability
    

The MIT ring/tattoo BP work used multi-electrode configurations for stability

Bioimpedence

.

For your first exploration:

- Start with 4 electrodes.
    
- It makes your data cleaner.
    
- Cleaner data = better ML.
    

---

## C. What Data Do You Actually Get?

You do NOT get “blood pressure” or “muscle fatigue.”

You get:

Z(t) = R(t) + jX(t)

Where:

- R(t) = resistance component
    
- X(t) = reactance component
    

Measured at some excitation frequency (say 50 kHz–200 kHz typically).

Over time, you get:

Z(t₀), Z(t₁), Z(t₂), ...

So for example, for jaw clenching:

- Muscle contracts
    
- Tissue compresses
    
- Blood shifts
    
- Impedance changes slightly
    

You’ll see:

ΔZ(t) oscillations  
Baseline shifts  
Micro-structure patterns

For BP, impedance dips at systole and peaks at diastole

Bioimpedence

.

For muscle:

- You may see slower envelope shifts.
    
- Less periodic than heartbeat.
    
- Larger sustained shifts during clenching.
    

---

## D. Sampling Strategy

Key decision variables:

- Excitation frequency (single vs multi-frequency)
    
- Sampling rate (100 Hz? 500 Hz?)
    
- Window length (200 ms? 1 s?)
    

For behavioral detection (lip biting):

- Likely 100–500 Hz sampling
    
- 200–500 ms sliding window
    
- Feature extraction per window
    

For fatigue:

- Longer windows (1–5 seconds)
    
- Envelope + trend features
    

---

## E. What Features You Actually Extract

You will likely NOT run raw waveform CNNs.

You extract:

Time-domain:

- Mean ΔZ
    
- RMS
    
- Variance
    
- Peak count
    
- Slope
    

Frequency-domain:

- Spectral centroid
    
- Dominant frequency
    
- Band energy
    

Waveform-shape:

- Rise time
    
- Area under curve
    
- Derivative features
    

Notice how this mirrors BP waveform feature logic

Bioimpedence

— but applied to muscle or behavior instead of arteries.

---

## F. TinyML Deployment Strategy

Here’s the smart angle.

Instead of:  
“Can we build a huge neural net?”

You ask:  
“What is the smallest model that works?”

Remember the open research gap: most papers ignore MCU constraints

Bioimpedence

.

You benchmark:

- Flash usage
    
- RAM usage
    
- Inference latency
    
- Power consumption
    

This becomes publishable by itself.




**Portable Detection of Apnea and Hypopnea Events Using Bio‑Impedance of the Chest and Deep Learning** — Tom Van Steenkiste et al. IEEE _Journal of Biomedical and Health Informatics_, 2020. DOI: 10.1109/JBHI.2020.2967872. Open PDF available.   
Summary (goal, hardware, electrodes, frequency, sampling): The authors propose a portable chest‑worn device (“ROBIN”) to use chest bioimpedance (bioZ) as a respiration surrogate for sleep apnea event detection, benchmarked against polysomnography (PSG). The system uses a tetrapolar configuration (two electrodes for current injection, two for voltage), plus an additional electrode used to keep signals within amplifier dynamic range. They set stimulation to **160 kHz** and record bioZ as **1024 Hz** complex‑valued time series, later reducing to magnitude and downsampling for storage.   
ML approach: A two‑phase LSTM model is used for automated event detection; preprocessing includes filtering/downsampling into epochs (details in the paper). On-device inference is not demonstrated; the MCU is described as storing data for offline processing.   
Key results: Using bioZ alone they report AUPRC 46.9% and accuracy 72.8% (plus sensitivity/specificity).   
Dataset: 25 patients with simultaneous ROBIN and PSG recordings.   
Why this matters for you: It is one of the clearest IEEE examples of **bioimpedance + deep learning in a wearable** for a non‑BP application, and it shows the “high‑rate physiology” end of the design space (useful if you decide to pursue sleep‑adjacent bruxism or respiration‑linked behaviours).

**iEat: automatic wearable dietary monitoring with bio‑impedance sensing** — Mengxi Liu et al. _Scientific Reports_, 2024. DOI: 10.1038/s41598-024-67765-5. Open PDF available.   
Summary: iEat reframes bioimpedance “motion artifacts” as signal, using **wrist‑to‑wrist impedance** changes induced by interactions among hands, utensils, mouth, and food. Hardware uses an **AD5941 AFE** and an **nRF52840 MCU** communicating via SPI and BLE; wet Ag/AgCl electrodes interface to skin. The experiment injects a **60 kHz** sinusoidal stimulus (50 mVpp), with **20 Hz output data rate**.   
ML approach: They evaluate neural models (CNN/RNN/transformer variants) and highlight the TinyHAR model as strong on their dataset; modeling uses sliding windows from magnitude+phase. In the published evaluation, inference is offline (NN on a computer), not embedded.   
Key results: Macro F1 **86.4%** for four intake‑related activities; macro F1 **64.2%** for seven food types.   
Dataset: 10 volunteers, 40 meals in a realistic table‑dining environment.   
Why this matters: It is a highly transferable pattern for **stim‑like behaviours**: your “lip/face touching” hypothesis can be reframed similarly—_contact and posture create alternative current paths_—and modeled with the same sliding‑window TinyML design philosophy.

**iFace: Hand‑Over‑Face Gesture Recognition Leveraging Impedance Sensing** — Liu et al. _Augmented Humans (AHs) 2024_ (ACM proceedings). DOI: 10.1145/3652920.3652923. Open PDF available (arXiv).   
Summary: iFace targets hand‑over‑face gestures using an unobtrusive impedance loop: **two electrodes on the shoulders** measure shoulder‑to‑shoulder impedance variation when the hands contact the face, creating new current paths. Their prototype again uses **AD5941 + nRF52840 + SPI + BLE**, wet Ag/AgCl electrodes, and reports **20 Hz sampling after synchronization**. The paper does not specify the exact chosen stimulus frequency (beyond AD5941 capability), so that parameter should be treated as unspecified.   
ML approach: A lightweight 1D‑CNN feature extractor (stacked conv layers + linear classifier) trained in PyTorch; evaluation described as user‑dependent classification. On-device inference is not shown.   
Key results: Macro F1 **82.58% ± 7.84%** across six gestures.   
Dataset: 8 participants, six hand‑over‑face gestures (plus a null class), ~20 repetitions per gesture per session across four sessions.   
Why this matters: This is the closest direct analogue to your **face touching / ADHD stim** direction and is exceptionally useful as a template: shoulder placement avoids face‑mounted sensors and is compatible with “invisible” wearability (under clothing).

**A bio‑impedance analysis method (BIAM) based on human hand anatomy for hand gesture recognition** — Haofeng Chen et al. IEEE _Transactions on Instrumentation and Measurement_, 2021. DOI: 10.1109/TIM.2021.3112775. Full text available via author upload.   
Summary: This work argues that EIT‑style wrist bands are not strictly necessary for gesture classification; instead, electrode placement guided by **hand anatomy** can yield highly discriminative impedance features with fewer electrodes. They use **five electrodes** on the hand surface, constant **40 kHz** excitation, and report **200 Hz output data rate** (20 frames/sec). Data are collected via a custom PC tool; impedance features are derived from multiple electrode pair measurements (a 10‑dimensional impedance feature is described).   
ML approach: Classical SVM with RBF kernel (scikit‑learn), cross‑validation by separating cycles into train/test. Classification is performed on a laptop (not embedded).   
Key results: 98.7% accuracy (hand gesture set) and 97.8% (pinch gestures), outperforming a comparable EIT‑style wrist placement baseline in their study.   
Dataset: 5 participants; 30 samples/gesture/cycle; 5 cycles; total **18,000 samples** across conditions.   
Why this matters: It demonstrates that **electrode placement is a first‑order design variable** and that high accuracy is possible with low electrode count—directly relevant to designing a jaw/face‑adjacent electrode layout for lip‑biting vs lip‑touching vs “idle.”

**Development of a Wearable Electrical Impedance Tomographic Sensor for Gesture Recognition With Machine Learning** — Jiafeng Yao et al. IEEE _Journal of Biomedical and Health Informatics_, 2019/2020. DOI: 10.1109/JBHI.2019.2945593. (Institutional PDF available.)   
Summary: This paper develops a wearable **8‑electrode EIT** bracelet and evaluates how electrode materials/shapes and contact impedance influence gesture recognition. The measurement chain described includes a Red Pitaya STEMlab generating a sinusoidal signal (capable 0–200 kHz), a VCCS, analog multiplexing, and a PC for reconstruction and classification. They argue **50 kHz** is a reasonable excitation frequency in their setup because contact impedance stabilizes and VCCS behaviour remains practical at that frequency.   
ML approach: Multiple ML algorithms are compared; “Medium Gaussian SVM” is identified as optimal in their tests. Inference is off‑device (PC).   
Key results: ~95% average recognition rate reported for three gestures, with electrode material choice affecting performance.   
Dataset: 3 subjects (as shown in reported result tables).   
Why this matters: If your professor pushes toward **spatially richer sensing** (e.g., distinguishing lip biting vs cheek biting vs jaw clench), EIT‑style multi‑electrode layouts are a path—though the hardware and power budget are more challenging than a single‑channel AD5940‑class solution.

**Machine learning algorithms to classify spinal muscular atrophy subtypes** — Tuhin Srivastava et al. _Neurology_, 2012. DOI: 10.1212/WNL.0b013e3182604395. Open access (PMC).   
Summary: This study is an early, clear demonstration that ML can turn EIM into a “better biomarker” when combined with an unrelated modality. Subjects undergo EIM and quantitative muscle ultrasound across four unilateral muscles; EIM is collected on an **Imp SFB7** device over **2–500 kHz**. They train an **SVM** to categorize muscles as normal vs SMA, normal vs SMA‑3, and SMA‑2 vs SMA‑3.   
ML approach: SVM‑based classification with repeated train/test partitioning to estimate cross‑validation performance (details in paper). Offline analysis.   
Key results: Example ROC‑AUC **0.928** for SMA‑2 vs SMA‑3 via SVM, outperforming EIM‑only and QMU‑only approaches.   
Dataset: 21 healthy, 15 SMA‑2, 10 SMA‑3 (165 individual muscles).   
Why this matters: Even if your end target is not diagnosis, it is a strong precedent for **multimodal fusion** (bioimpedance + IMU, or bioimpedance + acoustic/EMG) when single‑modality separability is weak—highly relevant if lip biting vs lip touching are subtle.

**Machine learning‑enhanced electrical impedance myography to diagnose and track spinal muscular atrophy progression** — Buket Sonbas Cobb et al., 2024. Open access (PMC).   
Summary: This work applies supervised ML to EIM in **infants**, where measurement quality and anatomy are especially challenging. They describe an infant‑specific probe with **three electrode arrays** (two longitudinal to muscle direction, one transverse), used with the **mView** system; they also mention automated prompts to repeat measurements when poor electrode contact is detected. Artifacts are explicitly filtered by excluding phase values above thresholds at specific frequencies (e.g., >25° at **20 kHz**) and other frequency‑dependent criteria.   
ML approach: Multiple supervised approaches evaluated; linear discriminant analysis (LDA) is emphasized as effective both for baseline discrimination and longitudinal tracking (details in full paper).   
Key results/metrics: The paper reports strong discrimination (including references to LDA-derived scores outperforming single‑frequency and high‑frequency slope measures in their comparisons).   
Dataset: 26 SMA infants and 27 healthy infants; measurements repeated over scheduled visits up to 24 months.   
Why this matters: It is an existence proof that EIM + ML can work in extremely hard regimes (small anatomy, variable contact). For your project, it supports the idea that **probe design + QC heuristics + ML** can beat “single metric at 50 kHz” thinking—useful for jaw/face wearables.

**Using machine learning algorithms to enhance the diagnostic performance of electrical impedance myography** — Sarbesh R Pandeya et al. _Muscle & Nerve_, 2022. DOI: 10.1002/mus.27664. (Full text not openly accessible from Wiley here; abstract-level details available.)   
Summary: The authors compare ML on **multifrequency EIM** features versus a single‑frequency metric (50 kHz phase) for classification across multiple disease mouse models. Data are from unilateral excised gastrocnemius across Duchenne model (D2‑mdx), ALS model (SOD1G93A), and db/db atrophy, plus wild type. Hardware and electrode geometry are unspecified in accessible abstracts.   
ML approach: Random Forest using multifrequency resistance/reactance/phase features. Offline.   
Key results: Example AUC **0.94** (RF) vs **0.52** (50 kHz phase) when comparing “all diseases vs WT.”   
Dataset: 80 diseased mice + 33 WT animals.   
Why this matters: It supports a design hypothesis you can take to your professor: **multifrequency features + lightweight classical ML** may yield large gains over any single‑frequency heuristic—important if you want a TinyML‑friendly classifier for “stim vs non‑stim.”

**Combining electromyographic and electrical impedance data sets through machine learning: A study in D2‑mdx and wild‑type mice** — Pandeya et al. _Muscle & Nerve_, 2023. DOI: 10.1002/mus.27963. Open PDF available via an academic lab mirror.   
Summary: This paper explores combining active (EMG) and passive (EIM) muscle electrical properties via ML for disease discrimination. It uses a specialized **needle iEMG** with **six electrodes** (two EMG, four EIM), which is conceptually relevant if you consider jaw/masseter sensing where surface electrodes may be impractical. Specific excitation frequencies and sampling are not provided in the accessible excerpt here.   
ML approach/results/dataset: The accessible excerpt frames the aim (D2‑mdx vs WT discrimination) and the multimodal approach; consult the full PDF for complete feature and metric breakdown.   
Why this matters: It is a strong precedent for “if impedance alone is ambiguous, fuse with EMG‑like activity,” which is directly relevant to jaw tension / bruxism‑adjacent sensing where both passive impedance and active contraction could be informative.