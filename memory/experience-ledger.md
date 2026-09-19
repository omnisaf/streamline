---
title: Experience Ledger — the growing stack of skills, roles & evidence
type: memory
status: living
created: 2026-08-02
tags: [experience, resume, skills, capability, cross-cutting, portfolio]
---

# Experience Ledger

**Purpose:** one durable, *append-only-ish* record of what Sathvik has actually done and can
actually do — the raw material for résumés, applications, interviews, LinkedIn posts, grad-school
statements, and for any agent asked "is he capable of X?".

> **Growth convention:** this file is meant to *accumulate*. When a project ships, a role ends, or a
> new skill is genuinely exercised (not merely read about), add a dated line to the relevant section.
> Prefer **evidence over adjectives** — name the chip, the protocol, the file, the outcome. Never
> delete history; move stale items to *Dormant* rather than removing them.
> Deep detail lives in leaf notes; this file is the index + the claim.

---

## Identity

Third-year → **final-year Electrical Engineering, McMaster University** (Hamilton, ON) as of
Sept 2026. Systems thinker; core strength is transferring frameworks across domains
(control theory ↔ DJing ↔ business ↔ biology). See [[Me]].

---

## Roles & positions

| Period | Role | Org | Evidence |
|---|---|---|---|
| May 2025 – Dec 2025 | **Embedded Systems / Firmware Intern** | **McRae Imaging** (healthcare venture, `lumentra`) | [[mcrae-circadian-lighting-project]] |
| ongoing | **Undergraduate Researcher** — bioimpedance / TinyML | McMaster, with Prof. **Elamien** | [[bioimpedance-tinyml-overview]] |
| ongoing | **Founder** — STRMLINE | independent | [[diy-automation-strmline]] |
| ongoing | **DJ / brand** — @streamlinesaf | Hamilton scene, MacTechNHouse/UKG | stream-1 notes |

---

## Technical skills stack

### Embedded / firmware *(strongest hard-skill evidence)*
- **ESP-IDF** end to end on macOS: CMake project structure, `idf.py` build/flash/monitor,
  `menuconfig`, component manager (`idf_component.yml`), vendoring drivers into `components/`.
- **MCUs:** ESP32-H2, ESP32-C6. (Adjacent/TinyML-relevant: nRF52840, Arduino Nano 33 BLE Sense.)
- **Zigbee** — genuine depth, not surface: coordinator + router + end-device roles, endpoint/
  cluster/attribute data model, attribute reporting intervals, BDB commissioning, binding,
  sleepy end devices & power tuning. Built a working multi-node mesh.
- **C on bare metal:** GPIO drivers, ISRs and callbacks, FreeRTOS (`vTaskDelay`, tasks, queues),
  `esp_timer`, NVS flash persistence, `esp_log`.
- **Debugging:** JTAG; reading vendor SDK source to diagnose non-obvious status codes.
- **Sensors/hardware bring-up:** DHT22, pressure pads, SSD1306 OLED, LED strips, GLEDOPTO RGBCCT.
- **Instrumentation:** GigaOptic spectrometer; photometric measurement (CCT, lumens, spread).

### Software & tooling
- **Git** — repos, branches, remotes, submodules, patches, bundles *(some of this learned 2026-08-02
  during the archive/cleanup job; self-assessed software depth is still the weak axis he wants to grow)*.
- **AI-assisted engineering** — claude.ai Projects (from McRae, his first), now Claude Code + this
  agentic vault. This is itself a differentiating skill worth claiming.
- Python (stdlib tooling, e.g. the vault dashboard generator).

### Domain knowledge
- **Photobiology / circadian science** — CCT's effect on melatonin, alertness, sleep; spectrum
  breadth vs intensity; therapeutic lighting for dementia and fall prevention.
- **Bioimpedance** — EIM physics, blood-pressure sensing, on-device inference. See stream-2 research.
- **Control systems** — the through-line: error/integral/derivative, magnitude vs phase, feedback,
  applied to hardware *and* to life. See [[control-systems-model-of-life]].

### Dormant / rusty
- Low-level C/C++ syntax goes rusty between projects — concepts stay, syntax needs a warm-up pass.
  (Pattern observed repeatedly; plan for a re-familiarisation day, don't treat it as a gap in ability.)

---

## Flagship evidence (the things to actually put on a résumé)

1. **Circadian smart-lighting mesh for elder care** (McRae, 2025). Designed and built a Zigbee
   network — ESP32-H2 coordinator computing solar-position-driven colour temperature (2700–5500 K,
   sunrise/sunset from day-of-year, NVS-persisted state, smooth transitions) commanding commercial
   RGBCCT fixtures, plus pressure-pad occupancy, temperature and door end devices. Goals: circadian
   alignment, fall prevention, and longitudinal data collection toward slowing dementia progression.
   → [[mcrae-circadian-lighting-project]]
2. **Bioimpedance / TinyML research** with Prof. Elamien — paper targeted Aug 2026.
   → [[bioimpedance-tinyml-overview]]
3. **STREAMLINE** — a self-designed agentic life-OS (this vault): skills, memory architecture,
   token-economics-aware retrieval contracts. Evidence of systems design + AI fluency.
4. **STRMLINE / @streamlinesaf** — brand, events, DJ practice. Evidence of shipping to a real
   audience and sustaining it.

---

## Reuse angles (what this experience unlocks)

- **Health-tech / medtech embedded roles** — rare combination of firmware + photobiology + a real
  deployed-context health product.
- **Smart building / IoT / lighting** — Zigbee mesh depth is directly marketable.
- **Grad school / research** — the McRae work is a credible origin story for sensor→inference→
  intervention research, and pairs with the bioimpedance paper.
- **Content** — the "engineering light to change human biology" story is genuinely compelling and
  underused; the LinkedIn post landed once and can be mined again.
- **Product ideas** — circadian control logic is portable to any environment-shaping product.

---

## Changelog
- **2026-08-02** — File created. Seeded from the McRae archive/cleanup session (LinkedIn post +
  `_archive/mcrae/` logs + source analysis of `esp_zb_circadian.c`). Established the append convention.

Related: [[mcrae-circadian-lighting-project]] · [[embedded-systems-skills]] · [[Me]] ·
[[bioimpedance-tinyml-overview]]
