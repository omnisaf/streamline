---
title: McRae circadian lighting — the internship project (domain + architecture)
type: memory
source: LinkedIn post (2025) + _archive/mcrae/ logs + source archive at ~/Documents/academics/mcrae-esp-archive
created: 2026-08-02
tags: [stream-2, embedded, zigbee, lighting, healthcare, circadian, mcrae, experience, portfolio]
---

# McRae Imaging — circadian smart lighting for elder care

**May 2025 – Dec 2025.** Internship at **McRae Imaging** (custom fabric printing, LED lighting,
silicone-edged graphics, fabric lightboxes — works with major global brands). Sathvik worked on
McRae's **new healthcare venture**, under **Venkat Venkataramanan, Chief Scientific Officer**
(note: `venkat` also appears in his people-map).

Company GitHub org was **`lumentra`** — the product line's name. Repo `lumentra/aladin` (no longer
accessible to him as of Aug 2026).

## The mission (the part worth reusing)

Smart lighting systems for **elder-care environments**, with three stacked goals:

1. **Circadian rhythm alignment** — replicate the broad spectrum of natural sunlight, including
   its daily transition from cool/bluish morning light to warm evening tones.
2. **Fall prevention** — occupancy/pressure sensing (bed-exit detection) driving lighting response.
3. **Cognitive health** — the ambitious end: improve sleep/alertness/mood, and potentially **slow
   the progression of dementia** through targeted light exposure.
4. **Longitudinal data collection** — systems log usage over time to feed research and iteration.
   *(This is the hook that makes the whole thing an AI/data play, not just a lighting play.)*

**Why this is strategically reusable:** it sits exactly on the seam of his two streams — hardware +
control systems + neuroscience + environment-shaping. It is the strongest existing evidence that
he can ship an embedded product in a health context. Cross-links naturally to bioimpedance/TinyML
(both are: sensor → MCU → inference → intervention, on a human body, over time).

## The science of light he actually learned

- Colour temperature (CCT) as a lever on the **biological clock** — cool light suppresses melatonin
  and drives alertness; warm light permits the evening melatonin rise.
- Spectrum matters, not just intensity — replicating sunlight's *breadth*, not a single peak.
- Measured lighting empirically: spot distribution/spread by **CCT and lumens**, using a
  **GigaOptic spectrometer**, on edge-lit lightboxes.

## The system he built (Zigbee mesh)

A **one-coordinator / many-end-device** mesh. Chips: **ESP32-H2** throughout, one node on **ESP32-C6**.

| Node | Role | Function |
|---|---|---|
| `cct_coordinator` | Coordinator | The brain. Computes circadian CCT, commands the lights. |
| `light_endpoint` | Endpoint | Receives light/level/colour commands. |
| `occupancy_ED` | End device | Pressure-pad occupancy → fall prevention. Sleeps to save battery. |
| `temp_sensor` | End device | Temp/humidity reporting (+ SSD1306 OLED). |
| `door_sensor_2` | Coordinator | Door state monitoring. |

### The circadian algorithm (`esp_zb_circadian.c`, 668 lines — the centrepiece)

- **CCT range 2700 K (warm) → 5500 K (cool)**, interpolated across the day.
- **Sunrise/sunset derived from day-of-year**, not hardcoded: a sinusoid
  `sin((day_of_year - 80) · 2π/365) · 3.5` gives seasonal day-length variation around a
  6:30/18:30 base, clamped to sane bounds (5–8 AM, 4–9 PM). Latitude/longitude **43.6 N, -79.3 W**
  (Greater Toronto / Hamilton).
- Interpolates min→max CCT rising to **solar noon**, then back down; night clamps to min CCT.
- Drives a commercial **GLEDOPTO RGBCCT controller's white channels** over Zigbee — i.e. he
  integrated with off-the-shelf hardware rather than building the luminaire.
- **State persisted in NVS** (survives power loss); `esp_timer` + FreeRTOS **queue + task** for
  scheduled updates; smooth `transition_time` fades; a **manual mode** overrides circadian mode.
- Tracks bound devices in a `gledopto_device_t` table (ieee addr, endpoint, short addr, bound,
  supports_cct).

**The transferable idea:** an autonomous, time-aware control loop with a slow setpoint trajectory,
local persistence, and graceful manual override. That pattern generalises far past lighting.

## Zigbee domain knowledge (durable — see also [[embedded-systems-skills]])

- **Roles:** Coordinator (one per network, forms it, assigns addresses) · Router (mains-powered,
  never sleeps, relays) · End Device (**can sleep** — battery; needs a parent).
- **Data model:** Device → **Endpoint** (1–240, one per function) → **Cluster** (e.g. `0x0406`
  Occupancy Sensing, `0x0000` Basic, `0x0003` Identify) → **Attributes** + Commands.
  Server = provides functionality; Client = consumes it.
- **Endpoint ≠ End Device** — a distinction he explicitly had to unlearn. Endpoints are functions
  *within* an ED/router.
- **Attribute reporting** beats polling: configure Min Interval (anti-flood), Max Interval
  (heartbeat), Reportable Change.
- **BDB commissioning** (Base Device Behavior): Factory New → Network Steering → Device
  Announcement → Binding → Normal Operation.
- **Gotcha worth remembering:** status `0x17` on Zigbee stack init is *not* a stack failure — it is
  `ESP_ZB_ZDO_SIGNAL_PRODUCTION_CONFIG_READY` reporting no production config in storage. Cost him
  real debugging time.

## Meta: first Claude-assisted project

This was **the first project he built using Claude** — via the claude.ai chat/Projects feature,
*not* Claude Code. Worth noting as the origin point of his AI-assisted-engineering practice; the
tooling has since escalated (Claude Code, this vault). Also the exemplar for
[[rituals-need-live-stakes]] — the mcrae logs sustained for months because people were watching.

## Where the artifacts live

**`~/Documents/academics/mcrae-esp-archive/`** (155 MB, created 2026-08-02) — source for all projects, patches
of his edits to Espressif's SDK, full 14-commit git history bundle, and `REBUILD.md` explaining how
to rebuild everything from scratch. ~9 GB of toolchains/build output was deleted; nothing authored
by him was lost. Original prose logs remain at `_archive/mcrae/`.

Related: [[embedded-systems-skills]] · [[experience-ledger]] · [[ai-lighting-control-system]] ·
[[bioimpedance-tinyml-overview]] · [[rituals-need-live-stakes]]
