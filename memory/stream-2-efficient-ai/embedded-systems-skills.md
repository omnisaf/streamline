---
title: Embedded-systems capability (mcrae technical state)
type: memory
source: ../mcrae/ (archived) — ESP fundamentals, Zigbee, ISR/FreeRTOS, daily logs
created: 2026-07-18
tags: [stream-2, embedded, esp32, zigbee, tinyml, capability, hardware]
---

# Embedded-systems capability — compact state (from mcrae)

A compact summary of the firmware/hardware skills he built during the **mcrae** embedded-systems work (full logs archived at `_archive/mcrae/`). This exists so the system knows what hardware he can actually build on — directly relevant to the bioimpedance/TinyML wearable.

## What he can do
- **ESP-IDF toolchain, end to end.** Full ESP-IDF setup on his own Mac (faster dev than the work machine): CMake directories, build paths, terminal/CLI navigation, cloning component drivers into project `components/` (e.g. `esp-idf-lib` for temp sensor + OLED). Comfortable compiling/flashing/monitoring in VS Code with GitHub Copilot assist.
- **Zigbee:** got both **coordinator and endpoint** Zigbee examples running; did initial Zigbee SDK research; understands Zigbee fundamentals.
- **Low-level C++ on MCUs:** GPIO driver (`driver/gpio.h`), logging (`esp_log.h`), FreeRTOS delays (`vTaskDelay`), **ISRs and callbacks** (button-press → callback pattern), pressure-pad GPIO.
- **JTAG debugging** to understand programs deeply enough to apply to custom applications.
- **Sensors/hardware bring-up:** DHT22 driver integration on ESP32-H2; edge-lit lightbox testing (spot distribution/spread by CCT & lumens, Lumetra + GigaOptic spectrometer).
- **Target MCU familiarity:** ESP32-H2 (also relevant TinyML MCUs: nRF52840, Arduino Nano 33 BLE Sense).

## Added from the full-source review (2026-08-02)
The note above was distilled from the mid-internship prose logs (~Oct 2025). Reviewing the actual
source archive shows the capability ran **considerably deeper** than this file claimed:

- **He shipped a working multi-node Zigbee mesh**, not just "got examples running": a coordinator
  (`cct_coordinator`) plus occupancy, temperature, door and light nodes.
- **ESP32-C6 as well as H2.**
- **FreeRTOS beyond `vTaskDelay`:** tasks, **queues**, `esp_timer` scheduled callbacks.
- **NVS flash persistence** — state surviving power loss.
- **Zigbee data model in depth** — endpoint/cluster/attribute, attribute-reporting intervals,
  binding, BDB commissioning, **sleepy end devices** and power tuning (he edited the SDK's
  `light_sleep` example specifically — battery life for elder-care sensors).
- **Modified vendor SDK source directly** and worked across two SDK releases.
- Language note: this is **C**, not C++ (ESP-IDF is a C framework) — worth stating correctly on a résumé.

Full project/domain context: [[mcrae-circadian-lighting-project]]. Consolidated claims for résumé
use: [[experience-ledger]]. Source + rebuild instructions: `~/Documents/academics/mcrae-esp-archive/REBUILD.md`.

## Where it stopped
Re-familiarized with low-level C quirks on Mac; ready to quickly rebuild the temp-sensor example, then move to harder custom programs. Took time off after. See [[rituals-need-live-stakes]] for *why* those logs were sustained (live stakes) — the meta-lesson.

## Why this matters
This is his hardware floor. The bioimpedance wearable needs exactly this stack (MCU + SPI/I2C to an AFE + on-device inference) — he is not starting from zero. Cross-links the research directly to a buildable skill set.

Related: [[bioimpedance-tinyml-overview]] · [[tinyml-project-ideas]] · [[rituals-need-live-stakes]] · [[projects/bioimpedance/README]]
