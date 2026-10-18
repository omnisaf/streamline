---
title: Proposal sections — intro review, II.(1), II.(5)–(7), module 4 (2026-09-27)
type: draft
status: draft
created: 2026-09-27
tags: [project/capstone, proposal]
---

# Proposal sections — 2026-09-27 (v2)

**v2 changes:** added II.(1). Module 4 is shorter and uses general math. Added a plain walkthrough of module 4. **Every letter is new**, in reading order. Re-paste all blocks.

Parts:
1. Review of your partner's intro work (II.1–4).
2. Paste block — II.(1). Sources **[a]–[c]**.
3. Paste block — II.(5)+(6) merged, plus II.(7). Sources **[d]–[s]**.
4. Paste block — module: *Superposition of Inputs and Latency Optimization*. Sources **[t]–[w]**.
5. Plain walkthrough of module 4, so you can explain it (not for the report).

Letters follow the order they first appear, across all three paste blocks. One groupmate can swap every letter for a number in one pass.
Where a source is already in the report, the note beside it says so. **[6]** (DMX512-A) is used directly, because it is already reference 6.

Every DOI was checked on Crossref on 2026-09-27. The other sources were checked by web search.

Word for "not baseline": **add-on** (replaces "stretch"). Add-ons come in three kinds: *better inputs*, *layers*, and *built-in options*.

---

## 1. Review of the intro (II.1–4)

**What is written:** part (2), and the start of part (3). Parts (1) and (4) are still empty. Part (1) is now in block 2 below.

**What she got right**
- The split into "knows the song beforehand" vs "reacts live" is our framing. Good.
- SoundSwitch, rekordbox, MaestroDMX and QLC+ are the right products.
- Prices are fine. Rekordbox ≈ $250 CAD/yr and MaestroDMX ≈ $1200 CAD match the USD prices in our research.

**What to fix**
1. **Part (3) misses our main point.** Her drawback is "MaestroDMX does not know mood". Mood is only one add-on. The real gap: *no existing system gets better when you give it more inputs.* Cheap systems are generic. Smart systems are expensive and locked to pre-analysed tracks. Superposition is our answer. The drawback must set that up.
2. **The mood claim is risky.** MaestroDMX markets itself as reacting to the energy and structure of the music. Saying it "lacks mood" invites an argument. Safer: it is a closed box. You cannot add DJ controls, pre-planned moments or other inputs to it, and it costs about $1200 CAD.
3. **QLC+ sentence contradicts itself.** QLC+ is free, but the next sentence says "require expensive software". Fix: QLC+ is free but needs a skilled operator to program every cue.
4. **Part (4) objectives** should name baseline + superposition + add-ons. Yesterday's intro draft used "Bronze / Silver / Gold". That is a straight ladder, which you rejected in ticket 8. Use "baseline + add-ons" instead.

**Other parts of the report that do not match the plan** (not hers, but worth a message to the group)
- **Abstract:** says the ML model drives the LEDs, and maps genre to colour (EDM = red, jazz = blue). That is not the plan. The baseline uses beat, tempo and frequency bands. Mood is an add-on. Superposition is not mentioned at all.
- **Overview line** (Section III) is one straight chain. It needs the superposition shape. Use Figure 1 from the figures folder.
- **ML module** says its output goes "directly to the embedded microcontroller attached to the LEDs". It should go to the superposition engine (your module).
- **Lighting module** treats DMX as "future". The plan has DMX on the Resonnce rig by Dec 10.
- **Budget:** add a DMX interface (~CAD $50) and a MIDI controller (~US$16). "Microcontroller" should become "laptop (host) + microcontroller DMX bridge".
- **Milestone chart:** "Scrope" typo; milestone 3 ends "Sept 27, 2027".

---

## 2. Paste block — II.(1)

### (1) Background

Live music is a large part of cultural and economic life. In Canada, the live music industry contributes about $10.9 billion to the economy each year and supports more than 100,000 jobs [a]. Much of this activity happens at a small scale: club nights, independent venues, student events and do-it-yourself parties. What audiences see strongly shapes how they experience the music. In a series of seven experiments, people judged musical performances more accurately from silent video than from the sound alone [b]. At a live event, lighting is the main visual layer, so it directly affects how the music is received.

Lighting that truly follows the music is hard to get. It needs fixtures, control software and, above all, a skilled operator who understands both the lights and the music. Large productions can pay for this. Small events usually cannot. Independent venues run on very thin margins: in the United Kingdom, 53% of grassroots music venues made no profit in 2025, and the average profit margin was 2.5% [c]. As a result, most small events run their lights on a fixed loop, or on a basic sound-active mode that pulses with the volume. The lights and the music run side by side, but they are not connected.

The stakeholders are the people who run these events (organisers, promoters and venues), the DJs and musicians who perform, and the audiences who attend. All three would benefit from lighting that responds to the music with the care of a human operator, at a cost and effort that a small event can manage.

### Sources for (1)

[a] Nordicity for the Canadian Live Music Association, *Hear and Now: Understanding the Economic Power and Potential of Canada's Live Music Industry*, Jan. 2025. [Online]. Available: https://www.canadianlivemusic.ca/economic-impact-assessment

[b] C.-J. Tsay, "Sight over sound in the judgment of music performance," *Proc. Natl. Acad. Sci. USA*, vol. 110, no. 36, pp. 14580–14585, 2013, doi: 10.1073/pnas.1221454110.

[c] Music Venue Trust, "Music Venue Trust Annual Report 2025," Jan. 2026. [Online]. Available: https://www.musicvenuetrust.com/2026/01/music-venue-trust-annual-report-2025/

---

## 3. Paste block — II.(5)+(6) and II.(7)

### (5)–(6) Applications and impact

The most direct application of this project is live music: club nights, concerts, festivals and do-it-yourself events. Its main benefit is creative freedom. Today, a lighting show that truly follows the music needs either software locked to pre-analysed tracks or a skilled operator at a lighting desk. This project gives that control to the people who run the event. An organiser builds a show from modules, sets how much the system does on its own, and can take over at any moment. The result is more creative control for less effort and lower cost. A small event can run a responsive show from a laptop and a DMX interface that costs about CAD $50 [d], compared with several hundred to over a thousand dollars for commercial systems [e], [f]. A large production can use the same platform to add inputs, such as DJ controls or planned highlight moments, and save hours of manual programming.

The larger benefit is to the experience itself. Dance music nightlife, when it is curated with care, has real social and emotional value. Dancing in time with other people increases social closeness and raises pain thresholds, a marker of endorphin release [g], and shared music strengthens social bonds [h]. Sound and light also work as a pair. People link music and colour through emotion in consistent ways [i], and the brain matches features across the senses, such as loud sounds with bright light [j]. Many mainstream clubs ignore this. Their lighting is built for constant stimulation, with strobes and colour changes that fire whether or not they fit the music. This system takes the opposite approach. It follows the tempo, structure and mood of the music, so that sound and light are each designed with care and then tuned to work together. This can raise the quality of both low-budget independent events and large productions, and make the therapeutic side of nightlife more deliberate.

The same features make the system useful outside the venue. Music therapy reduces symptoms of depression [k], and bright light therapy is an established treatment for mood disorders [l]. Recent studies also show that combined sound and light stimulation at 40 Hz produces measurable effects in the brain [m], [n]. Research on music and light together needs tools that are controlled and repeatable. Because every input and output in this system is modular and logged, it can serve as a low-cost research platform. A researcher could keep the music fixed and change only the lighting, or the reverse, and record exactly what participants saw and heard.

Finally, the project takes a considered approach to how people and AI share control. Many AI tools produce a finished result that the user can only accept or reject. This system instead drafts a show inside the same editor the user works in, and every automatic decision can be seen, changed or switched off. This follows established principles for mixed-initiative and human-centred AI design [o]–[q]: the machine does the repetitive work, and the person keeps authorship. The same approach applies to other creative software, where automation should handle the tedious steps and leave the creative decisions to people.

### (7) Regulatory compliance

The system must comply with the standards for lighting control and for public flashing light. Communication with fixtures follows ANSI E1.11-2024 (DMX512-A) [6]. Because the system produces flashing automatically, it must protect people with photosensitive epilepsy. The output stage will enforce a limit of no more than three flashes per second, as set out in WCAG 2.2 [r] and the Epilepsy Foundation expert consensus [s]. This limit is applied to the final combined output, so no combination of inputs or user settings can exceed it.

### Sources for (5)–(7)

[d] M5Stack Docs, "Unit DMX." [Online]. Available: https://docs.m5stack.com/en/unit/Unit-DMX (accessed Sep. 24, 2026).

[e] SoundSwitch, "Shop." [Online]. Available: https://www.soundswitch.com/shop *(same source as her [soundswitch citation] in part 2 — merge them)*

[f] MaestroDMX, "MaestroDMX." [Online]. Available: https://maestrodmx.com/products/maestrodmx *(same as her [MaestroDMX citation] — merge them)*

[g] B. Tarr, J. Launay, and R. I. M. Dunbar, "Silent disco: Dancing in synchrony leads to elevated pain thresholds and social closeness," *Evol. Hum. Behav.*, vol. 37, no. 5, pp. 343–349, 2016, doi: 10.1016/j.evolhumbehav.2016.02.004.

[h] B. Tarr, J. Launay, and R. I. M. Dunbar, "Music and social bonding: 'Self-other' merging and neurohormonal mechanisms," *Front. Psychol.*, vol. 5, Art. no. 1096, 2014, doi: 10.3389/fpsyg.2014.01096.

[i] S. E. Palmer, K. B. Schloss, Z. Xu, and L. R. Prado-León, "Music–color associations are mediated by emotion," *Proc. Natl. Acad. Sci. USA*, vol. 110, no. 22, pp. 8836–8841, 2013, doi: 10.1073/pnas.1212562110.

[j] C. Spence, "Crossmodal correspondences: A tutorial review," *Atten. Percept. Psychophys.*, vol. 73, no. 4, pp. 971–995, 2011, doi: 10.3758/s13414-010-0073-7.

[k] S. Aalbers *et al.*, "Music therapy for depression," *Cochrane Database Syst. Rev.*, no. 11, Art. no. CD004517, 2017, doi: 10.1002/14651858.CD004517.pub3.

[l] R. N. Golden *et al.*, "The efficacy of light therapy in the treatment of mood disorders: A review and meta-analysis of the evidence," *Am. J. Psychiatry*, vol. 162, no. 4, pp. 656–662, 2005, doi: 10.1176/appi.ajp.162.4.656.

[m] H. F. Iaccarino *et al.*, "Gamma frequency entrainment attenuates amyloid load and modifies microglia," *Nature*, vol. 540, pp. 230–235, 2016, doi: 10.1038/nature20587.

[n] A. J. Martorell *et al.*, "Multi-sensory gamma stimulation ameliorates Alzheimer's-associated pathology and improves cognition," *Cell*, vol. 177, no. 2, pp. 256–271, 2019, doi: 10.1016/j.cell.2019.02.014.

[o] E. Horvitz, "Principles of mixed-initiative user interfaces," in *Proc. SIGCHI Conf. Human Factors Comput. Syst. (CHI '99)*, Pittsburgh, PA, USA, 1999, pp. 159–166, doi: 10.1145/302979.303030.

[p] S. Amershi *et al.*, "Guidelines for human-AI interaction," in *Proc. CHI Conf. Human Factors Comput. Syst. (CHI '19)*, Glasgow, U.K., 2019, pp. 1–13, doi: 10.1145/3290605.3300233.

[q] B. Shneiderman, "Human-centered artificial intelligence: Reliable, safe & trustworthy," *Int. J. Human–Comput. Interact.*, vol. 36, no. 6, pp. 495–504, 2020, doi: 10.1080/10447318.2020.1741118.

[r] W3C, "Success Criterion 2.3.1: Three flashes or below threshold," in *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 2023. [Online]. Available: https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold

[s] G. Harding, A. J. Wilkins, G. Erba, G. L. Barkley, and R. S. Fisher, "Photic- and pattern-induced seizures: Expert consensus of the Epilepsy Foundation of America Working Group," *Epilepsia*, vol. 46, no. 9, pp. 1423–1425, 2005, doi: 10.1111/j.1528-1167.2005.31305.x.

---

## 4. Paste block — module: Superposition of Inputs and Latency Optimization

### Superposition of Inputs and Latency Optimization

The purpose of this module is to combine every active input into one lighting show, and to do it fast enough that the lights stay in time with the music. The baseline input is audio alone, which already drives a complete show. Every other input is a layer placed on top: DJ controls over MIDI, a clean line signal from the mixer, data from the DJ's players, mood estimates from the machine learning module, or highlight moments planned for chosen tracks. We call this superposition. Each layer changes the show, but none is required. If a layer's equipment is not connected on a given night, the show still runs.

In physics, superposition means that the total response of a linear system is the sum of its responses to each input. This module applies the same idea to lighting:

  L(t) = B(t) + Σₖ wₖ · Aₖ(t)

Here L(t) is the lighting output at time t, B(t) is the base show from the audio, Aₖ(t) is the change requested by layer k, and wₖ is a weight between 0 and 1 that sets how much that layer counts. A missing layer simply has a weight of zero. The weight can also follow the layer's confidence, so a noisy input, such as a mood estimate from a microphone in a loud room, automatically counts for less.

Real lighting is not linear, so a plain sum is not enough. Values can pass a fixture's maximum. Some settings, such as colour and position, cannot be added the way brightness can. Too many layers acting at once can turn the show into visual noise. The module therefore keeps the sum above as a mixing stage and passes its result through one output stage:

  L_out(t) = S(L(t))

The function S applies a blend rule for each type of setting, based on the merge rules used by professional lighting consoles [t], limits every value to the fixture's range, and enforces the limit of three flashes per second [r]. However many layers are active, the output stays valid and safe.

The second challenge is time. People notice when sound leads vision by more than about 45 ms [u]. The total delay is the sum of the delays of each stage:

  D = D_capture + D_analysis + D_output

Each stage involves a trade-off. For example, a longer analysis window gives finer frequency detail but adds delay, since an FFT of N samples at sampling rate fₛ spans N/fₛ seconds. The module reduces delay in three ways. Fast features, such as beats and flashes, run on a short, high-priority path, while slow features, such as mood, run separately so they can never hold up a flash. Because beats are regular, the next beat can be predicted and its light cue sent early, which hides the delay for steady rhythms [v]. Finally, the real end-to-end delay is measured and calibrated, since general-purpose computers often add more delay than expected [w].

Latency also decides where each add-on belongs. Mood changes over seconds, so it can run on the slow path without harming timing. It may work live on a clean line signal but not on a noisy microphone, and when the DJ's player reports which track is loaded, mood can be calculated before the track starts. Testing will decide which mode each feature uses. The show builder will display the current delay and processor load as a budget bar, and every added module will show its own cost. This lets the user find the best balance between features and responsiveness for each event.

**Deliverables:** a mixing engine that runs the base layer with at least one live MIDI layer by December; measured end-to-end delay for microphone and line input; and the latency display in the show builder.

### Sources for the module (continue after [s])

[t] ETC, "HTP and LTP," *Hog 4 Software Manual*, sec. 2.5. [Online]. Available: https://www.etcconnect.com/webdocs/Controls/HOG/HTML/en/sect-htp_ltp.htm

*[r] (WCAG 2.2) is cited again here. It is already in the list above.*

[u] *Relative Timing of Sound and Vision for Broadcasting*, Rec. ITU-R BT.1359-1, ITU, 1998. [Online]. Available: https://www.itu.int/rec/R-REC-BT.1359-1-199811-I/en

[v] A. M. Stark, M. E. P. Davies, and M. D. Plumbley, "Real-time beat-synchronous analysis of musical audio," in *Proc. 12th Int. Conf. Digital Audio Effects (DAFx-09)*, Como, Italy, 2009. *(same as [stark paper] in the Rhythm module — merge them)*

[w] A. P. McPherson, R. H. Jack, and G. Moro, "Action-sound latency: Are our tools fast enough?," in *Proc. Int. Conf. New Interfaces Musical Expression (NIME)*, Brisbane, Australia, 2016.

---

## 5. Module 4, explained plainly (for you and your groupmate, not for the report)

**One sentence:** module 4 is the mixing desk for lighting. Many inputs go in, one safe show comes out, and it happens fast enough to look in time.

**1. The base show.** The mic hears the music. Modules 1 and 3 turn that into numbers: how loud the bass is, and when the beat hits. That alone drives a full show. This is **B**.

**2. The layers.** Other inputs can add to that show. The DJ turns the reverb knob, and the lights wash out. The ML model says the song is sad, and the colours cool down. Each of these is a layer, **A**. If a layer is not plugged in tonight, nothing breaks. It just adds zero.

**3. The volume knobs.** Each layer has a weight, **w**, from 0 to 1. Think of it as a volume fader on a mixer. The user sets it. The system can also turn it down on its own when the input is unreliable, like a mood guess from a noisy mic.

**4. The formula.** Output = base + (each layer × its weight), all added up. That is superposition: the same idea as adding waves in physics.

**5. The safety box, S.** Adding things up can break things. Brightness can go past 100%. You cannot "add" red and a position. Too many layers look like chaos. So the sum goes through one final box that fixes all of that. It uses the same rules real lighting desks use. It also caps flashing at 3 per second, for epilepsy safety.

**6. The speed problem.** If the light comes more than about 45 ms after the sound, people notice. Every step adds a little delay: listening, analysing, sending to the lights. Three tricks keep it fast:
- Fast things (beats) and slow things (mood) run on separate tracks. The slow track can never delay a flash.
- Beats are regular, so the system guesses the next one and sends the light a little early.
- The system measures its real delay and corrects for it.

**7. The screen.** The show builder shows a delay bar. Add a module, and you see what it costs. The user picks the balance between more features and faster response.

**If someone asks "why is this a real engineering module?"** Two hard problems: mixing many signals that do not add neatly (non-linear), and keeping the whole chain under a human perception limit.

---

Related: [[projects/capstone/README|capstone]] · [[introduction-v1]] · [[idea-esp-preset-box]] · figures in `drafts/figures/`
