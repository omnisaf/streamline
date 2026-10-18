---
title: Introduction v1 (proposal, Section II)
type: draft
status: draft
created: 2026-09-26
tags: [project/capstone, proposal]
---

# Introduction v1

Built from the intro guide in [[abstract-v2-and-intro-guide]], including his edit to item 5 (therapeutic use).
About 640 words, roughly 1 page in the template. Citations continue from the doc's existing [1]–[6].
Every reference below was checked: DOIs against Crossref, prices and standards in the repo research tickets #4, #5, #7.

---

## II. Introduction

Live music venues depend on lighting to shape how an audience experiences a performance. Yet most small venues, student events, and independent club nights cannot afford a dedicated lighting technician. On those nights, the lights either run a fixed preset loop or are operated by whoever is available, and the result has little to do with the music being played.

Existing solutions fall into two groups. The first group knows the song. SoundSwitch ($199 lifetime licence plus a DMX interface) [7] and the lighting mode in rekordbox (about US$180 per year plus an interface) [8], [9] generate a show for each track in advance. However, both only work inside specific DJ software, and both fall back to generic loops the moment a track has not been pre-analysed [9]. The second group works with any audio. MaestroDMX (about US$899) [10], the free QLC+ [11], and low-cost sound-active fixtures react to whatever they hear, but only to the last beat. They have no knowledge of song structure, mood, or what the DJ is doing. At the professional end, the best shows are fully timecoded to a pre-recorded set. This gives excellent results, but it is expensive, slow to program, and removes the performer's freedom to change the set live.

The gap is clear. Low-cost systems are reactive and generic. Intelligent systems are expensive and locked to pre-programmed material. No existing system scales its performance to the amount of information it is given.

The objective of this project is to build a low-cost, do-it-yourself lighting controller, run from a laptop or microcontroller, that closes this gap through two design principles. The first is **hypermodularity**. With only a microphone, the system extracts frequency content, tempo, and percussive events and produces a solid audio-reactive show. Each additional input, such as a direct mixer feed, data from the DJ's equipment, or a machine learning model that recognises the emotion of a track, improves the output but is never required. The same principle applies to output: one show is mapped onto whatever fixtures are connected, from a single LED strip to a full club rig. The second is **fluid autonomy**, which builds on research into mixed-initiative and human-AI interaction [12], [13]. The system can pre-analyse a track and generate a complete show, which a human may edit, override, or leave untouched. Control therefore slides freely between fully automatic and fully manual. Deliverables are staged in three levels. Bronze is microphone input driving an LED strip. Silver adds a direct audio feed, mood recognition, and a real venue rig over DMX. Gold adds DJ-equipment data, editable AI-generated shows, and automatic output rescaling across rigs.

Beyond entertainment, this system is a platform for studying the therapeutic side of music and light. Mainstream nightlife lighting is often designed for constant stimulation rather than for how an audience actually feels. A system that tracks the emotion and structure of the music can instead be tuned toward wellbeing. Both music and light already have clinical evidence behind them. Music therapy reduces symptoms of depression [14], bright light therapy is an established treatment for mood disorders [15], and group music experiences strengthen social bonding [16]. Recent work has also shown that combined audio and visual stimulation at 40 Hz produces measurable effects in the brain [17], [18]. Because every input and output in our system is modular and logged, it can serve as a controlled, low-cost environment where researchers study music therapy, light therapy, and the intersection of the two.

The expected impact spans several areas. Economically, the full DMX hardware path costs about CAD $50 using an ESP32 microcontroller and an isolated DMX transceiver [19], compared with hundreds of dollars for commercial systems. For human factors, generating a show automatically and letting a person refine it saves hours of manual programming while keeping creative control. For aesthetics, lighting that follows the mood and structure of the music produces a more coherent experience than beat-only reaction.

Finally, the system must comply with relevant standards. Communication with fixtures follows ANSI E1.11-2024 (DMX512-A) [20]. Because the system produces automatic flashing, it will enforce the photosensitive seizure limit of no more than three flashes per second, as set out in WCAG 2.2 [21] and the Epilepsy Foundation expert consensus [22].

---

## References to add (continue after the doc's [6])

[7] SoundSwitch, "Shop." [Online]. Available: https://www.soundswitch.com/shop

[8] AlphaTheta, "Plans & pricing | rekordbox." [Online]. Available: https://rekordbox.com/en/plan/

[9] AlphaTheta, "FAQ: Lighting function | rekordbox." [Online]. Available: https://rekordbox.com/en/support/faq/lighting-7/

[10] MaestroDMX, "MaestroDMX" (product page). [Online]. Available: https://maestrodmx.com/products/maestrodmx

[11] QLC+ project, "Q Light Controller+." [Online]. Available: https://www.qlcplus.org/

[12] E. Horvitz, "Principles of mixed-initiative user interfaces," in *Proc. SIGCHI Conf. Human Factors Comput. Syst. (CHI '99)*, Pittsburgh, PA, USA, 1999, pp. 159–166, doi: 10.1145/302979.303030.

[13] S. Amershi *et al.*, "Guidelines for human-AI interaction," in *Proc. CHI Conf. Human Factors Comput. Syst. (CHI '19)*, Glasgow, U.K., 2019, pp. 1–13, doi: 10.1145/3290605.3300233.

[14] S. Aalbers *et al.*, "Music therapy for depression," *Cochrane Database Syst. Rev.*, no. 11, Art. no. CD004517, 2017, doi: 10.1002/14651858.CD004517.pub3.

[15] R. N. Golden *et al.*, "The efficacy of light therapy in the treatment of mood disorders: A review and meta-analysis of the evidence," *Am. J. Psychiatry*, vol. 162, no. 4, pp. 656–662, 2005, doi: 10.1176/appi.ajp.162.4.656.

[16] B. Tarr, J. Launay, and R. I. M. Dunbar, "Music and social bonding: 'Self-other' merging and neurohormonal mechanisms," *Front. Psychol.*, vol. 5, Art. no. 1096, 2014, doi: 10.3389/fpsyg.2014.01096.

[17] H. F. Iaccarino *et al.*, "Gamma frequency entrainment attenuates amyloid load and modifies microglia," *Nature*, vol. 540, pp. 230–235, 2016, doi: 10.1038/nature20587.

[18] A. J. Martorell *et al.*, "Multi-sensory gamma stimulation ameliorates Alzheimer's-associated pathology and improves cognition," *Cell*, vol. 177, no. 2, pp. 256–271, 2019, doi: 10.1016/j.cell.2019.02.014.

[19] M5Stack Docs, "Unit DMX." [Online]. Available: https://docs.m5stack.com/en/unit/Unit-DMX (accessed Sep. 24, 2026).

[20] *Entertainment Technology — USITT DMX512-A, Asynchronous Serial Digital Data Transmission Standard for Controlling Lighting Equipment and Accessories*, ANSI E1.11-2024, ESTA, 2024.

[21] W3C, "Success Criterion 2.3.1: Three flashes or below threshold," in *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 2023. [Online]. Available: https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold

[22] G. Harding, A. J. Wilkins, G. Erba, G. L. Barkley, and R. S. Fisher, "Photic- and pattern-induced seizures: Expert consensus of the Epilepsy Foundation of America Working Group," *Epilepsia*, vol. 46, no. 9, pp. 1423–1425, 2005, doi: 10.1111/j.1528-1167.2005.31305.x.

Related: [[projects/capstone/README|capstone]] · [[abstract-v2-and-intro-guide]]
