
**IMPORTANT DISTINCTION:**
I've been confusing endpoint and end device (ED), endpoints are part of EDs / router devices. An endpoint is a function of a device; an occupancy sensor would usually just have 1 endpoint, for binary state of occupancy, with multiple clusters of data for that occupancy state.
Wheras a temp sensor that reports temp and humidity would have a temp endpoint and a humidity endpoint. 

 ### **1.1 Zigbee Network Roles**

**Coordinator**: The network brain that forms the network, assigns addresses, and manages routing. Typically your Zigbee gateway (like Home Assistant's Zigbee dongle). **Only one per network**.

**Router**: Mains-powered devices that extend network range by relaying messages. They never sleep.

**End Device (ED)**: Your occupancy sensor will be this type. Cannot route messages for others but **can sleep to save battery**. Must have a parent (coordinator or router) to communicate through.
### 1.2 Zigbee Data Model: Endpoints, Clusters, and Attributes

Think of your Zigbee device as a building with multiple floors:
  
**Endpoint**: A logical "floor" in your device (numbered 1-240). Each endpoint represents one function. Your sensor will have endpoint 1 for occupancy sensing.

**Cluster**: A "room" on each floor containing related functionality. Clusters have IDs like 0x0406 (Occupancy Sensing) or 0x000F (Binary Input). Each cluster contains:

- **Attributes**: Individual data points (like "occupancy state" = occupied/unoccupied)
- **Commands**: Actions the cluster can perform

**Server vs Client Role**:
- **Server** = provides the functionality (your sensor provides occupancy data)
- **Client** = consumes the functionality (Home Assistant reads your data)
CLUSTERS are identified as server clusters or client clusters
  
**Example Structure for Our Sensor**:

```

Device

└── Endpoint 1

	├── Basic Cluster (0x0000) - Device info

	├── Identify Cluster (0x0003) - Device identification

	└── Occupancy Sensing Cluster (0x0406) - Occupancy detection

		└── Occupancy Attribute (0x0000) - Value: occupied (1) or unoccupied (0)

```
  
### 1.3 Attribute Reporting

  Rather than Home Assistant constantly polling "are you occupied?", your device proactively **reports** when state changes. You configure:

**Min Interval**: Don't report more frequently than this (prevents flooding)

**Max Interval**: Report at least this often even if unchanged (heartbeat)

**Reportable Change**: Minimum value change to trigger report

For binary sensors (occupied/unoccupied), any state change triggers immediate reporting.

### 1.4 Network Joining Process (BDB Commissioning)

  **BDB** = Base Device Behavior, the standard commissioning process:

1. **Factory New**: Device has no network info, needs to join

2. **Network Steering**: Device scans channels, finds coordinator, requests to join

3. **Device Announcement**: After joining, device announces itself to the network

4. **Binding**: Device establishes reporting relationships with coordinator

5. **Normal Operation**: Device operates, sleeps, reports as configured



*** error u used to be concerned with when initializing zigbee stack, you would get 0x17 status: fail. that wasn't the zigbee stack init failing, it was this:
/**
* Overview:
* - Indicates whether a specific part of the production configuration was found.
* When generated:
* - After restoring the production configuration.
* Status code:
* - ESP_OK: Production configuration successfully loaded from storage.
* - ESP_FAIL: No production configuration found in storage.
* Payload:
* - None
ESP_ZB_ZDO_SIGNAL_PRODUCTION_CONFIG_READY = 0x17, ""

