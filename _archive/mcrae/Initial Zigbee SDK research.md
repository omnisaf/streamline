# ESP Zigbee SDK Deep Dive: Coordinator-Based Circadian Lighting

**You don't need NCP mode.** For an ESP32-H2 coordinator managing circadian rhythm lighting with sensors, **use SoC (System-on-Chip) mode** with direct ESP Zigbee SDK APIs. NCP architecture adds unnecessary complexity, doubles latency, requires a second processor, and doesn't support end devices—critical limitations with zero benefits for your use case. The 96 MHz ESP32-H2 easily handles both Zigbee coordination and circadian calculations.

This guide synthesizes User Guide sections 5.1-5.7 from the ESP Zigbee SDK documentation, focusing on practical implementation patterns for coordinator-based automation systems.

## Network Coprocessor (NCP) Architecture: Not Relevant for Your Project

**What NCP Is:** A split-stack design separating the Zigbee protocol across two processors. The NCP (typically ESP32-H2) runs the complete Zigbee stack (MAC, Network, APS, ZDO layers) and handles 802.15.4 radio operations. The Host (ESP32, ESP32-S3, or Linux) runs the application layer (ZCL) and communicates with the NCP via UART/SPI using Espressif's ZNSP protocol.

**Why It Exists:** Gateway applications requiring powerful host processors for Wi-Fi/Ethernet bridging, Matter-Zigbee bridges, cloud integration (ESP RainMaker), or complex web interfaces. Think Zigbee2MQTT coordinators with network connectivity.

**Performance Trade-offs:** NCP adds 10ms latency (20ms total vs 10ms for SoC), doubles development complexity (two codebases), and costs more (two chips). Only supports Coordinator and Router roles—no End Devices. The serial bottleneck reduces network throughput by ~50% for transceiver-only designs.

**Your Use Case Verdict:** A single ESP32-H2 in SoC mode provides simpler development, better performance, lower cost, and sufficient processing power for circadian lighting logic (time-based color/brightness calculations). Use NCP only if you later add Wi-Fi connectivity, web interfaces, or cloud integration.

## Application Support (APS) Layer: Managing Multi-Device Communication

The APS layer bridges the Network layer and Application Framework, providing essential services for coordinator-based multi-device systems.

### Core APS Functionality

**APSDE-DATA.Request** enables custom packet transmission with full control:

```c
esp_zb_apsde_data_req_t req;
uint8_t custom_data[] = "sensor_update";
req.dst_addr_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;
req.dst_addr.addr_short = 0x1234;  // Light device address
req.dst_endpoint = 10;
req.profile_id = ESP_ZB_AF_HA_PROFILE_ID;
req.cluster_id = 0xFFC0;  // Custom cluster
req.src_endpoint = 1;
req.asdu = custom_data;
req.asdu_length = sizeof(custom_data);
req.tx_options = (ESP_ZB_APSDE_TX_OPT_ACK_TX | ESP_ZB_APSDE_TX_OPT_FRAG_PERMITTED);

esp_zb_lock_acquire(portMAX_DELAY);
esp_zb_aps_data_request(&req);
esp_zb_lock_release();
```

**Addressing Modes** support different communication patterns:

- **16-bit unicast** (`ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT`): Direct device control
- **Group multicast** (`ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT`): Control multiple lights simultaneously
- **64-bit IEEE** (`ESP_ZB_APS_ADDR_MODE_64_ENDP_PRESENT`): When short address unknown
- **Binding indirect** (`ESP_ZB_APS_ADDR_MODE_DST_ADDR_ENDP_NOT_PRESENT`): Automatic sensor-to-light routing

### Practical Implementation: Sensor-to-Light Coordination

For collecting sensor data and controlling lights:

```c
// Handle incoming sensor data
bool zb_apsde_data_indication_handler(esp_zb_apsde_data_ind_t ind) {
    if (ind.status == 0x00 && ind.cluster_id == ESP_ZB_ZCL_CLUSTER_ID_TEMP_MEASUREMENT) {
        int16_t temperature = *(int16_t*)ind.asdu;
        
        // Process temperature and trigger light adjustments
        if (temperature > THRESHOLD) {
            control_lights_group(ROOM_LIGHTS_GROUP, false);
        }
        return true;
    }
    return false;
}
```

**Group Communication** enables efficient multi-light control:

```c
// Add lights to group during setup
esp_zb_zcl_groups_add_group_cmd_t add_cmd;
add_cmd.group_id = 0x0001;  // Room group
add_cmd.zcl_basic_cmd.dst_addr_u.addr_short = light_addr;
add_cmd.zcl_basic_cmd.dst_endpoint = LIGHT_ENDPOINT;
add_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;
esp_zb_zcl_groups_add_group_cmd_req(&add_cmd);

// Control entire group with single command
esp_zb_zcl_on_off_cmd_t group_cmd;
group_cmd.zcl_basic_cmd.dst_addr_u.addr_short = 0x0001;
group_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT;
group_cmd.on_off_cmd_id = ESP_ZB_ZCL_CMD_ON_OFF_TOGGLE_ID;
esp_zb_zcl_on_off_cmd_req(&group_cmd);
```

**Binding** creates automatic sensor-actuator relationships without coordinator intervention—sensors directly control bound lights when motion detected, reducing coordinator load and improving response time.

**Network Sizing Configuration** for larger deployments:

```c
esp_zb_overall_network_size_set(100);  // Support 100 devices
esp_zb_aps_src_binding_table_size_set(20);
esp_zb_aps_dst_binding_table_size_set(20);
esp_zb_aps_set_fragment_max_window_size(8);  // Max fragmentation performance
```

## Custom Clusters: Exchanging Non-Standard Data

Custom clusters enable proprietary data exchange beyond standard ZCL clusters—essential for circadian-specific parameters, custom sensor readings, or specialized control commands.

### Creating Custom Clusters

**Custom cluster IDs must be ≥ `ESP_ZB_CUSTOM_CLUSTER_ID_MIN_VAL`** (manufacturer-specific range).

**Server-side custom cluster** (device receiving commands/storing data):

```c
#define CUSTOM_CLUSTER_ID 0xff00
#define CUSTOM_SERVER_ENDPOINT 0x01

esp_zb_attribute_list_t *custom_cluster = esp_zb_zcl_attr_list_create(CUSTOM_CLUSTER_ID);

// Add reportable string attribute (sensor data)
uint8_t custom_attr_value[] = "\x0bhello world";  // First byte = string length
esp_zb_custom_cluster_add_custom_attr(
    custom_cluster, 
    0x0000,  // Attribute ID
    ESP_ZB_ZCL_ATTR_TYPE_CHAR_STRING,
    ESP_ZB_ZCL_ATTR_ACCESS_WRITE_ONLY | ESP_ZB_ZCL_ATTR_ACCESS_REPORTING,
    custom_attr_value
);

// Add read-write 16-bit attribute (configuration parameter)
uint16_t custom_attr2 = 0x1234;
esp_zb_custom_cluster_add_custom_attr(
    custom_cluster,
    0x0001,
    ESP_ZB_ZCL_ATTR_TYPE_U16,
    ESP_ZB_ZCL_ATTR_ACCESS_READ_WRITE,
    &custom_attr2
);

// Add to cluster list
esp_zb_cluster_list_add_custom_cluster(cluster_list, custom_cluster, ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
```

**Client-side custom cluster** (device sending commands):

```c
// Create client cluster without attributes
esp_zb_attribute_list_t *custom_cluster = esp_zb_zcl_attr_list_create(CUSTOM_CLUSTER_ID);
esp_zb_cluster_list_add_custom_cluster(cluster_list, custom_cluster, ESP_ZB_ZCL_CLUSTER_CLIENT_ROLE);
```

### Sending Custom Commands

```c
#define CUSTOM_COMMAND_REQ 0x0000

esp_zb_zcl_custom_cluster_cmd_req_t req;
uint8_t payload[] = "\x0eHi, espressif";  // First byte = length

req.zcl_basic_cmd.dst_addr_u.addr_short = 0x1234;
req.zcl_basic_cmd.dst_endpoint = CUSTOM_SERVER_ENDPOINT;
req.zcl_basic_cmd.src_endpoint = CUSTOM_CLIENT_ENDPOINT;
req.address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;
req.cluster_id = CUSTOM_CLUSTER_ID;
req.profile_id = ESP_ZB_AF_HA_PROFILE_ID;
req.direction = ESP_ZB_ZCL_CMD_DIRECTION_TO_SRV;
req.custom_cmd_id = CUSTOM_COMMAND_REQ;
req.data.type = ESP_ZB_ZCL_ATTR_TYPE_CHAR_STRING;
req.data.size = sizeof(payload);
req.data.value = payload;

esp_zb_lock_acquire(portMAX_DELAY);
esp_zb_zcl_custom_cluster_cmd_req(&req);
esp_zb_lock_release();
```

### Handling Custom Commands

Register action handler to receive custom cluster commands:

```c
static esp_err_t zb_custom_cmd_handler(const esp_zb_zcl_custom_cluster_command_message_t *message) {
    ESP_RETURN_ON_FALSE(message, ESP_FAIL, TAG, "Empty message");
    ESP_RETURN_ON_FALSE(message->info.status == ESP_ZB_ZCL_STATUS_SUCCESS, 
                        ESP_ERR_INVALID_ARG, TAG, "Error status: %d", message->info.status);
    
    ESP_LOGI(TAG, "Custom command %d from 0x%04hx", 
             message->info.command.id, message->info.src_address.u.short_addr);
    ESP_LOG_BUFFER_CHAR(TAG, ((uint8_t*)message->data.value) + 1, message->data.size - 1);
    
    // Process command - e.g., update circadian parameters
    if (message->info.command.id == CUSTOM_COMMAND_REQ) {
        // Extract and apply circadian settings
        update_circadian_schedule(message->data.value);
    }
    
    return ESP_OK;
}

static esp_err_t zb_action_handler(esp_zb_core_action_callback_id_t callback_id, const void *message) {
    switch (callback_id) {
        case ESP_ZB_CORE_CMD_CUSTOM_CLUSTER_REQ_CB_ID:
            return zb_custom_cmd_handler((esp_zb_zcl_custom_cluster_command_message_t*)message);
        default:
            break;
    }
    return ESP_OK;
}
```

### Attribute Validation Hooks

Validate incoming writes before accepting:

```c
static int zb_zcl_custom_cluster_check_value_handler(uint16_t attr_id, uint8_t endpoint, uint8_t *value) {
    if (attr_id == 0x0001) {
        uint16_t new_value = *(uint16_t*)value;
        if (new_value < MIN_VALID || new_value > MAX_VALID) {
            ESP_LOGW(TAG, "Invalid value %d for attribute 0x%04x", new_value, attr_id);
            return ESP_ERR_INVALID_ARG;  // Reject write
        }
    }
    return ESP_OK;  // Accept write
}

esp_zb_zcl_custom_cluster_handlers_t custom_handler = {
    .cluster_id = CUSTOM_CLUSTER_ID,
    .cluster_role = ESP_ZB_ZCL_CLUSTER_SERVER_ROLE,
    .check_value_cb = zb_zcl_custom_cluster_check_value_handler,
    .write_attr_cb = NULL  // Optional write notification callback
};
esp_zb_zcl_custom_cluster_handlers_update(custom_handler);
```

**Use Cases for Circadian Lighting:**

- **Custom configuration cluster:** Store circadian schedule parameters (sunrise/sunset times, color temperature curves)
- **Custom sensor cluster:** Exchange non-standard sensor data (ambient light quality, spectral measurements)
- **Custom control cluster:** Implement advanced lighting commands (smooth transitions, adaptive brightness profiles)

## Groups and Scenes: Coordinating Multiple Lights

Groups and Scenes enable sophisticated multi-device coordination essential for circadian systems affecting entire rooms.

### Groups Cluster (5.4)

**Groups** collect multiple endpoints for simultaneous control—critical for applying circadian changes to all room lights at once.

**Creating Groups:**

```c
// Add light endpoint to group
esp_zb_zcl_groups_add_group_cmd_t add_group;
add_group.group_id = 0x0001;  // Living room
add_group.zcl_basic_cmd.dst_addr_u.addr_short = light_short_addr;
add_group.zcl_basic_cmd.dst_endpoint = LIGHT_ENDPOINT;
add_group.zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT;
add_group.address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;

esp_zb_lock_acquire(portMAX_DELAY);
esp_zb_zcl_groups_add_group_cmd_req(&add_group);
esp_zb_lock_release();
```

**Handling Group Operation Responses:**

```c
static esp_err_t zb_zcl_group_operation_resp(esp_zb_zcl_groups_operate_group_resp_message_t message) {
    if (message.info.status == ESP_ZB_ZCL_STATUS_SUCCESS) {
        switch (message.info.command.id) {
            case ESP_ZB_ZCL_CMD_GROUPS_ADD_GROUP:
                ESP_LOGI(TAG, "Added endpoint %d to group %d", 
                         message.info.src_endpoint, message.group_id);
                break;
            case ESP_ZB_ZCL_CMD_GROUPS_REMOVE_GROUP:
                ESP_LOGI(TAG, "Removed endpoint %d from group %d",
                         message.info.src_endpoint, message.group_id);
                break;
        }
    }
    return ESP_OK;
}
```

**Controlling Groups:**

```c
// Apply circadian update to entire group
esp_zb_zcl_color_move_to_color_temperature_cmd_t color_cmd;
color_cmd.zcl_basic_cmd.dst_addr_u.addr_short = 0x0001;  // Group ID
color_cmd.zcl_basic_cmd.dst_endpoint = 0xFF;  // Group endpoint (broadcast)
color_cmd.zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT;
color_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT;
color_cmd.color_temperature = calculate_circadian_temp();  // MIRED value
color_cmd.transition_time = 600;  // 60 seconds (units of 100ms)

esp_zb_zcl_color_move_to_color_temperature_cmd_req(&color_cmd);
```

**Critical Limitation:** Group casting uses broadcast to devices with `macRxOnWhenIdle = TRUE`. **Sleepy end devices cannot benefit from Groups or Scenes clusters**—this addresses your issue with third-party sleepy devices leaving the network. Use routers for lights requiring group control.

### Scenes Cluster (5.6)

**Scenes** store predefined attribute configurations across multiple clusters and devices—perfect for circadian presets ("morning", "midday", "evening", "night").

**Scene Structure:** Each scene links to a group ID and stores:

- Scene Group ID
- Scene ID (0x00-0xFF)
- Scene Name
- Transition Time
- Extension Field Sets (cluster attributes)

**Creating Scene-Capable Light:**

```c
esp_zb_cluster_list_t *cluster_list = esp_zb_zcl_cluster_list_create();

// Add mandatory clusters
esp_zb_cluster_list_add_basic_cluster(cluster_list, 
    esp_zb_basic_cluster_create(&light_cfg.basic_cfg), 
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
    
esp_zb_cluster_list_add_identify_cluster(cluster_list,
    esp_zb_identify_cluster_create(&light_cfg.identify_cfg),
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
    
// Groups and Scenes clusters enable scene support
esp_zb_cluster_list_add_groups_cluster(cluster_list,
    esp_zb_groups_cluster_create(&light_cfg.groups_cfg),
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
    
esp_zb_cluster_list_add_scenes_cluster(cluster_list,
    esp_zb_scenes_cluster_create(&light_cfg.scenes_cfg),
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
```

**Storing Scenes:**

```c
// Store current light state as "Morning" scene
esp_zb_zcl_scenes_store_scene_cmd_t store_cmd;
store_cmd.zcl_basic_cmd.dst_addr_u.addr_short = 0x0001;  // Group
store_cmd.zcl_basic_cmd.dst_endpoint = 0xFF;
store_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT;
store_cmd.group_id = 0x0001;
store_cmd.scene_id = 0x01;  // Morning scene

esp_zb_zcl_scenes_store_scene_cmd_req(&store_cmd);
```

**Recalling Scenes:**

```c
// Recall "Evening" scene
esp_zb_zcl_scenes_recall_scene_cmd_t recall_cmd;
recall_cmd.zcl_basic_cmd.dst_addr_u.addr_short = 0x0001;
recall_cmd.zcl_basic_cmd.dst_endpoint = 0xFF;
recall_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT;
recall_cmd.group_id = 0x0001;
recall_cmd.scene_id = 0x03;  // Evening scene
recall_cmd.transition_time = 1200;  // 120 seconds smooth transition

esp_zb_zcl_scenes_recall_scene_cmd_req(&recall_cmd);
```

**Circadian Implementation Strategy:**

1. **Setup Phase:** Create groups per room, configure lights with Groups + Scenes clusters
2. **Scene Definition:** Store 4-6 scenes per group representing circadian phases (dawn, morning, midday, afternoon, evening, night)
3. **Runtime Logic:** Coordinator calculates current circadian phase, recalls appropriate scene
4. **Smooth Transitions:** Use transition_time to imperceptibly shift between scenes (10-20 minutes)

**Advantage Over Direct Control:** Scenes execute on devices themselves, reducing coordinator messaging overhead and enabling synchronized multi-cluster updates (color temperature + brightness + saturation simultaneously).

## OTA Firmware Updates: Remote Maintenance

OTA (Over-The-Air) updates enable wireless firmware distribution without physical access—essential for deployed coordinator and light systems.

### OTA Architecture

**OTA Server** (typically coordinator) hosts firmware images and serves them to **OTA Clients** (end devices, routers). The process uses ZCL OTA Upgrade Cluster (0x0019).

**ESP32-H2 Coordinator as OTA Server:**

```c
// Enable OTA server during initialization
esp_zb_ota_server_cfg_t ota_server_cfg = {
    .ota_endpoint = OTA_SERVER_ENDPOINT,
};

// Register OTA upgrade handler
esp_zb_core_action_handler_register(zb_action_handler);
```

**OTA Image Format:**

```
|----OTA Header----|---------Sub-elements---------|
| Fixed header     | Upgrade image, security      |
| Manufacturer ID  | credentials, etc.            |
| Image Type       |                              |
| File Version     |                              |
| Zigbee Stack Ver |                              |
```

**Creating OTA Image:**

Any ESP-IDF compiled binary can be used. Store in filesystem (SPIFFS, LittleFS, SD card):

```c
// Example: Store OTA image in partition
const esp_partition_t *ota_partition = esp_partition_find_first(
    ESP_PARTITION_TYPE_DATA,
    ESP_PARTITION_SUBTYPE_ANY,
    "ota_storage"
);
```

### OTA Update Process

**Client Initiates Query:**

1. Client sends Query Next Image Request to server
2. Server responds with image availability and metadata
3. Client requests image blocks via Image Block Request
4. Server transmits blocks with progress tracking
5. Client validates image, applies update, reboots

**Handling OTA Server Events:**

```c
static esp_err_t zb_ota_upgrade_server_status_handler(esp_zb_zcl_ota_upgrade_server_query_image_message_t message) {
    if (message.server_status == ESP_ZB_ZCL_OTA_UPGRADE_SERVER_QUERY_JITTER) {
        ESP_LOGI(TAG, "OTA server query from 0x%04hx", message.zcl_addr.u.short_addr);
        ESP_LOGI(TAG, "OTA version: 0x%08lx, image type: 0x%04x, manufacturer: 0x%04x",
                 message.ota_upgrade_file_version, message.ota_upgrade_image_type,
                 message.ota_upgrade_manufacturer);
        // Approve or reject based on version/manufacturer
    }
    return ESP_OK;
}
```

**Client-side Implementation:**

```c
// Configure OTA client
esp_zb_ota_client_cfg_t ota_client_cfg = {
    .ota_endpoint = OTA_CLIENT_ENDPOINT,
};

// Handle OTA status changes
case ESP_ZB_ZCL_OTA_UPGRADE_STATUS_APPLY:
    if (/* accept new image */) {
        ESP_LOGI(TAG, "Applying OTA update...");
        esp_restart();  // Reboot to apply new firmware
    }
    break;
```

### OTA Optimization

**Performance tuning** for faster updates (up to 8.1 KB/s):

```
// In menuconfig
OTA_UPGRADE_MAX_DATA_SIZE = 223  // Recommended frame size
FREERTOS_HZ = 1000               // Increase from default 100
IEEE802154_TIMING_OPTIMIZATION = enabled
```

**Delta OTA:** Transmit only firmware differences rather than complete images—significantly reduces transfer size for incremental updates. Enable in menuconfig under Zigbee OTA options.

**Security Considerations:**

- Use manufacturer ID verification to prevent unauthorized firmware
- Implement version checks to prevent downgrades
- Consider cryptographic signature verification for production systems

**Coordinator OTA Strategy:** Coordinators require special handling—update via external interface (USB, Wi-Fi if using gateway architecture) or implement dual-image bootloader to prevent network disruption.

## Attribute Reporting: Automated Data Collection

Reporting enables devices to autonomously push attribute changes to the coordinator—essential for sensor data collection without constant polling.

### Configuring Reporting

**Report Configuration Parameters:**

- **Direction:** `ESP_ZB_ZCL_CMD_DIRECTION_TO_SRV` (device reports) or `ESP_ZB_ZCL_CMD_DIRECTION_TO_CLI` (receive reports)
- **Min Interval:** Minimum seconds between reports
- **Max Interval:** Maximum seconds between reports (ensures periodic updates)
- **Reportable Change:** Minimum value change triggering report

**Configuring Temperature Sensor Reporting:**

```c
esp_zb_zcl_config_report_cmd_t report_cmd = {0};
int16_t temp_change = 100;  // 1°C change (units of 0.01°C)

report_cmd.zcl_basic_cmd.dst_addr_u.addr_short = sensor_short_addr;
report_cmd.zcl_basic_cmd.dst_endpoint = SENSOR_ENDPOINT;
report_cmd.zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT;
report_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;
report_cmd.clusterID = ESP_ZB_ZCL_CLUSTER_ID_TEMP_MEASUREMENT;

esp_zb_zcl_config_report_record_t *record = &report_cmd.record_field[0];
record->direction = ESP_ZB_ZCL_CMD_DIRECTION_TO_SRV;
record->attributeID = ESP_ZB_ZCL_ATTR_TEMP_MEASUREMENT_VALUE_ID;
record->attrType = ESP_ZB_ZCL_ATTR_TYPE_S16;
record->min_interval = 10;   // Report at least every 10 seconds
record->max_interval = 300;  // Report at most every 5 minutes
record->reportable_change = &temp_change;

report_cmd.record_number = 1;

esp_zb_lock_acquire(portMAX_DELAY);
esp_zb_zcl_config_report_cmd_req(&report_cmd);
esp_zb_lock_release();
```

**Local Device Reporting Configuration:**

```c
// Configure reporting on local device
static void configure_local_reporting(void) {
    esp_zb_zcl_reporting_info_t reporting_info = {0};
    
    reporting_info.direction = ESP_ZB_ZCL_CMD_DIRECTION_TO_SRV;
    reporting_info.ep = LOCAL_ENDPOINT;
    reporting_info.cluster_id = ESP_ZB_ZCL_CLUSTER_ID_TEMP_MEASUREMENT;
    reporting_info.cluster_role = ESP_ZB_ZCL_CLUSTER_SERVER_ROLE;
    reporting_info.attr_id = ESP_ZB_ZCL_ATTR_TEMP_MEASUREMENT_VALUE_ID;
    reporting_info.u.send_info.min_interval = 10;
    reporting_info.u.send_info.max_interval = 300;
    reporting_info.u.send_info.def_min_interval = 10;
    reporting_info.u.send_info.def_max_interval = 300;
    reporting_info.u.send_info.delta.u16 = 100;
    reporting_info.dst.profile_id = ESP_ZB_AF_HA_PROFILE_ID;
    
    esp_zb_zcl_update_reporting_info(&reporting_info);
}
```

### Handling Report Indications

```c
static esp_err_t zb_attribute_reporting_handler(const esp_zb_zcl_report_attr_message_t *message) {
    ESP_RETURN_ON_FALSE(message, ESP_FAIL, TAG, "Empty message");
    ESP_RETURN_ON_FALSE(message->status == ESP_ZB_ZCL_STATUS_SUCCESS,
                        ESP_ERR_INVALID_ARG, TAG, "Error status: %d", message->status);
    
    ESP_LOGI(TAG, "Report from 0x%04x ep %d to ep %d cluster 0x%04x",
             message->src_address.u.short_addr, message->src_endpoint,
             message->dst_endpoint, message->cluster);
    
    if (message->cluster == ESP_ZB_ZCL_CLUSTER_ID_TEMP_MEASUREMENT) {
        int16_t temperature = *(int16_t*)message->attribute.data.value;
        ESP_LOGI(TAG, "Temperature: %.2f°C", temperature / 100.0);
        
        // Trigger circadian adjustment based on ambient conditions
        adjust_circadian_for_temperature(temperature);
    }
    
    return ESP_OK;
}

// Register in action handler
case ESP_ZB_CORE_REPORT_ATTR_CB_ID:
    return zb_attribute_reporting_handler((esp_zb_zcl_report_attr_message_t*)message);
```

### Active Reporting

Manually trigger attribute reports:

```c
// Force immediate temperature report
esp_zb_zcl_report_attr_cmd_t report_cmd;
int16_t current_temp = read_temperature_sensor();

report_cmd.zcl_basic_cmd.dst_addr_u.addr_short = coordinator_addr;
report_cmd.zcl_basic_cmd.dst_endpoint = COORDINATOR_ENDPOINT;
report_cmd.zcl_basic_cmd.src_endpoint = SENSOR_ENDPOINT;
report_cmd.address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT;
report_cmd.clusterID = ESP_ZB_ZCL_CLUSTER_ID_TEMP_MEASUREMENT;
report_cmd.attributeID = ESP_ZB_ZCL_ATTR_TEMP_MEASUREMENT_VALUE_ID;
report_cmd.cluster_role = ESP_ZB_ZCL_CLUSTER_SERVER_ROLE;

esp_zb_zcl_report_attr_cmd_req(&report_cmd);
```

**Debugging Reporting Issues:**

1. Verify device joined: `esp_zb_bdb_dev_joined()`
2. Check reporting flag: `esp_zb_zcl_get_attribute()` returns `ESP_ZB_ZCL_ATTR_ACCESS_REPORTING`
3. Confirm binding exists: `esp_zb_zdo_binding_table_req()`
4. Ensure reportable_change exceeded
5. Verify attribute type is reportable (not all types support reporting)

**Critical Insight:** The system reserves reporting slots equal to attributes marked for reporting at initialization. Configure all reportable attributes during device setup to avoid `ESP_ERR_NO_MEM` errors when adding reporting later.

## CLI Debugging: Observing Network Interactions

ESP Zigbee SDK provides `esp_zigbee_all_device_types_app` example—a comprehensive CLI tool for debugging Zigbee networks.

### Setting Up CLI Tool

**Installation:**

```bash
git clone https://github.com/espressif/esp-zigbee-sdk --depth 1
cd esp-zigbee-sdk/examples/esp_zigbee_all_device_types_app
idf.py set-target esp32h2  # or esp32c6
idf.py menuconfig  # Configure trust center key if needed
idf.py build flash monitor
```

**Features:**

- Join existing networks
- Send raw ZCL commands to any cluster
- Read/write attributes
- Discover devices and endpoints
- Configure bindings
- Send manufacturer-specific commands

### Key CLI Commands

**Reading Attributes:**

```bash
# Read color temperature from light
zcl cmd -c 0x300 -a read -d 0x4db8 --dst-ep 10 -e 10 --profile 0x104 -p 0x07000a00
```

**Sending Commands:**

```bash
# Move to color temperature (MIRED value 153 = 6500K)
zcl send_raw -d 0x4db8 --dst-ep 10 -e 10 --profile 0x104 -c 0x300 --cmd 0xa -p 0x99000400

# Move to color temperature (MIRED 366 = 2730K - warm white)
zcl send_raw -d 0x4db8 --dst-ep 10 -e 10 --profile 0x104 -c 0x300 --cmd 0xa -p 0x6e010400

# Manufacturer-specific command (0xaa) for manufacturer 0x131B (Espressif)
zcl send_raw -d 0x4db8 --dst-ep 10 -e 10 --profile 0x104 -c 0x0 --cmd 0xaa -p 0x1337c0d3 --manuf 0x131B
```

**Network Operations:**

```bash
# List devices
zdo dev_list

# Read node descriptor
zdo desc -d 0x4db8

# Create binding
zdo bind -d 0x4db8 --src-ep 1 --dst-ep 10 -c 0x0006
```

### Application-Level Debug Logging

**Enable Trace Logging:**

```c
#include "esp_zigbee_trace.h"

// Before esp_zb_init()
#if CONFIG_ESP_ZB_TRACE_ENABLE
esp_zb_set_trace_level_mask(
    ESP_ZB_TRACE_LEVEL_CRITICAL,
    ESP_ZB_TRACE_SUBSYSTEM_MAC | ESP_ZB_TRACE_SUBSYSTEM_APP
);
#endif
```

**Enable Debug Mode in menuconfig:**

```
Component config → Zigbee → Zigbee Enable → Zigbee Debug Mode = enabled
```

**Thread Safety for CLI/Application Interaction:**

```c
// ALWAYS acquire lock before calling Zigbee APIs from non-Zigbee tasks
void my_application_task(void *pvParameters) {
    while(1) {
        esp_zb_lock_acquire(portMAX_DELAY);
        esp_zb_zcl_color_move_to_color_temperature_cmd_req(&cmd);
        esp_zb_lock_release();
        
        vTaskDelay(pdMS_TO_TICKS(60000));
    }
}
```

**Monitoring Stack Usage:**

```c
// Check task stack high water mark
UBaseType_t stack_remaining = uxTaskGetStackHighWaterMark(NULL);
ESP_LOGI(TAG, "Stack remaining: %lu bytes", stack_remaining);
```

### Practical Debugging Workflow

1. **Flash CLI tool** to second ESP32-H2
2. **Join coordinator network** using CLI
3. **Discover devices** and endpoints with `zdo dev_list`
4. **Send test commands** to verify light responses
5. **Monitor logs** from both coordinator and CLI simultaneously
6. **Use Wireshark with Zigbee sniffer** (nRF52840 dongle) to capture raw packets

**Capturing Logs for Debugging:**

```bash
# Use screen or minicom instead of idf.py monitor for complete logs
screen /dev/ttyUSB0 115200
# or
minicom -D /dev/ttyUSB0 -b 115200
```

Include ELF file (`build/project_name.elf`) when sharing logs with Espressif—enables complete stack trace analysis for library assertions.

## Circadian Rhythm Lighting Implementation

Implementing color temperature transitions based on time of day requires coordinating the Time cluster, Color Control cluster, and application logic.

### Color Temperature Fundamentals

**MIRED (Micro Reciprocal Degree)** is the standard unit:

- MIRED = 1,000,000 / Color Temperature (Kelvin)
- Warm White (2000K) = 500 MIRED
- Neutral White (4000K) = 250 MIRED
- Cool White (6500K) = 154 MIRED

**Typical Circadian Values:**

- Dawn/Dusk: 2000-2500K (400-500 MIRED) - warm amber
- Morning: 3000-4000K (250-333 MIRED) - warm white
- Midday: 5000-6500K (154-200 MIRED) - cool white
- Evening: 2700-3000K (333-370 MIRED) - warm white
- Night: 2000-2200K (455-500 MIRED) - very warm

### Creating Color-Temperature-Controllable Light

**Critical:** Use manual cluster creation rather than `esp_zb_color_dimmable_light_ep_create()` to properly configure color temperature attributes:

```c
esp_zb_attribute_list_t *color_cluster = esp_zb_zcl_attr_list_create(ESP_ZB_ZCL_CLUSTER_ID_COLOR_CONTROL);

// Set color mode to temperature (not X/Y coordinates)
uint8_t color_mode = 0x0002;  // ColorTemperatureMireds mode
esp_zb_color_control_cluster_add_attr(color_cluster, 
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_COLOR_MODE_ID, &color_mode);

// Set color capabilities to support temperature
uint16_t color_capabilities = 0x0010;  // Color temperature supported
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_COLOR_CAPABILITIES_ID, &color_capabilities);

// Define temperature range
uint16_t min_temp = 154;  // 6500K (cool limit)
uint16_t max_temp = 500;  // 2000K (warm limit)
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_COLOR_TEMP_PHYSICAL_MIN_MIREDS_ID, &min_temp);
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_COLOR_TEMP_PHYSICAL_MAX_MIREDS_ID, &max_temp);

// Set current temperature with valid default
uint16_t current_temp = 250;  // 4000K startup
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_COLOR_TEMPERATURE_ID, &current_temp);

// Add remaining mandatory attributes (use 0 for unused)
uint16_t zero_attr = 0;
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_CURRENT_X_ID, &zero_attr);
esp_zb_color_control_cluster_add_attr(color_cluster,
    ESP_ZB_ZCL_ATTR_COLOR_CONTROL_CURRENT_Y_ID, &zero_attr);

esp_zb_cluster_list_add_color_control_cluster(cluster_list, color_cluster, 
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);
```

### Circadian Calculation Logic

```c
// Circadian calculation based on time of day
typedef struct {
    uint8_t hour;
    uint16_t mired_temp;
    uint8_t brightness_pct;
} circadian_keyframe_t;

// Define circadian curve with keyframes
const circadian_keyframe_t circadian_curve[] = {
    {0,  480, 5},    // Midnight: 2083K, very dim
    {6,  450, 10},   // Dawn: 2222K, dim
    {9,  300, 80},   // Morning: 3333K, bright
    {12, 200, 100},  // Noon: 5000K, full
    {15, 250, 90},   // Afternoon: 4000K, bright
    {18, 333, 60},   // Dusk: 3000K, moderate
    {21, 400, 30},   // Evening: 2500K, dim
    {23, 460, 10},   // Night: 2174K, very dim
};

// Linear interpolation between keyframes
uint16_t calculate_circadian_temperature(uint8_t hour, uint8_t minute) {
    float time_fraction = hour + (minute / 60.0);
    
    // Find surrounding keyframes
    for (int i = 0; i < sizeof(circadian_curve) / sizeof(circadian_keyframe_t) - 1; i++) {
        if (time_fraction >= circadian_curve[i].hour && 
            time_fraction < circadian_curve[i+1].hour) {
            
            float segment_progress = (time_fraction - circadian_curve[i].hour) /
                                    (circadian_curve[i+1].hour - circadian_curve[i].hour);
            
            return circadian_curve[i].mired_temp + 
                   segment_progress * (circadian_curve[i+1].mired_temp - 
                                      circadian_curve[i].mired_temp);
        }
    }
    
    return circadian_curve[0].mired_temp;  // Default midnight value
}
```

### Coordinator Implementation

```c
// FreeRTOS task for circadian updates
void circadian_controller_task(void *pvParameters) {
    time_t now;
    struct tm timeinfo;
    
    while (1) {
        // Get current time (sync via Time cluster or SNTP)
        time(&now);
        localtime_r(&now, &timeinfo);
        
        // Calculate circadian values
        uint16_t target_temp = calculate_circadian_temperature(timeinfo.tm_hour, timeinfo.tm_min);
        uint8_t target_brightness = calculate_circadian_brightness(timeinfo.tm_hour, timeinfo.tm_min);
        
        ESP_LOGI(TAG, "Circadian update: %02d:%02d -> %d MIRED, %d%%", 
                 timeinfo.tm_hour, timeinfo.tm_min, target_temp, target_brightness);
        
        // Apply to all lights via group
        esp_zb_lock_acquire(portMAX_DELAY);
        
        // Color temperature command
        esp_zb_zcl_color_move_to_color_temperature_cmd_t color_cmd = {
            .zcl_basic_cmd.dst_addr_u.addr_short = ALL_LIGHTS_GROUP,
            .zcl_basic_cmd.dst_endpoint = 0xFF,
            .zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT,
            .address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT,
            .color_temperature = target_temp,
            .transition_time = 600  // 60 second smooth transition (imperceptible)
        };
        esp_zb_zcl_color_move_to_color_temperature_cmd_req(&color_cmd);
        
        // Brightness command
        esp_zb_zcl_level_move_to_level_cmd_t level_cmd = {
            .zcl_basic_cmd.dst_addr_u.addr_short = ALL_LIGHTS_GROUP,
            .zcl_basic_cmd.dst_endpoint = 0xFF,
            .zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT,
            .address_mode = ESP_ZB_APS_ADDR_MODE_16_GROUP_ENDP_NOT_PRESENT,
            .level = (target_brightness * 254) / 100,  // Convert % to 0-254
            .transition_time = 600
        };
        esp_zb_zcl_level_move_to_level_cmd_req(&level_cmd);
        
        esp_zb_lock_release();
        
        // Update every minute for smooth progression
        vTaskDelay(pdMS_TO_TICKS(60000));
    }
}
```

### Sensor-Triggered Adjustments

Integrate ambient sensor data to adapt circadian curve:

```c
static esp_err_t handle_sensor_report(const esp_zb_zcl_report_attr_message_t *message) {
    if (message->cluster == ESP_ZB_ZCL_CLUSTER_ID_ILLUMINANCE_MEASUREMENT) {
        uint16_t lux = *(uint16_t*)message->attribute.data.value;
        
        // Adjust circadian curve based on ambient light
        if (lux < 100) {
            // Dark environment: reduce brightness
            apply_brightness_override(0.5);  // 50% of calculated brightness
        } else if (lux > 1000) {
            // Bright environment: increase to compensate
            apply_brightness_override(1.2);  // 120% of calculated
        }
    }
    
    if (message->cluster == ESP_ZB_ZCL_CLUSTER_ID_OCCUPANCY_SENSING) {
        bool occupied = *(bool*)message->attribute.data.value;
        
        if (!occupied) {
            // Unoccupied: dim to minimum
            override_to_night_mode();
        } else {
            // Occupied: restore circadian curve
            restore_circadian_mode();
        }
    }
    
    return ESP_OK;
}
```

### Time Synchronization

Maintain accurate time for circadian calculations:

```c
// Add Time cluster to coordinator endpoint
esp_zb_time_cluster_cfg_t time_cfg = {
    .time = 0,  // Will be updated
    .time_status = 0x03  // Master + Synchronized
};
esp_zb_cluster_list_add_time_cluster(cluster_list,
    esp_zb_time_cluster_create(&time_cfg),
    ESP_ZB_ZCL_CLUSTER_SERVER_ROLE);

// Update time periodically (e.g., from SNTP if Wi-Fi available)
void update_zigbee_time(void) {
    time_t now;
    time(&now);
    uint32_t zigbee_time = (uint32_t)(now - 946684800);  // Seconds since 2000-01-01
    
    esp_zb_zcl_set_attribute_val(
        COORDINATOR_ENDPOINT,
        ESP_ZB_ZCL_CLUSTER_ID_TIME,
        ESP_ZB_ZCL_CLUSTER_SERVER_ROLE,
        ESP_ZB_ZCL_ATTR_TIME_TIME_ID,
        &zigbee_time,
        false
    );
}
```

## Multi-Device Management Best Practices

**Device Discovery and Tracking:**

```c
// Maintain device table
typedef struct {
    uint16_t short_addr;
    uint8_t ieee_addr[8];
    uint8_t endpoint;
    uint16_t device_id;
    bool online;
} managed_device_t;

managed_device_t device_table[MAX_DEVICES];

// Handle device join events
case ESP_ZB_NWK_SIGNAL_DEVICE_ASSOCIATED:
    uint16_t new_addr = *(uint16_t*)esp_zb_app_signal_get_params(p_sg_p);
    ESP_LOGI(TAG, "Device 0x%04x joined", new_addr);
    
    // Query device for endpoint information
    esp_zb_zdo_active_ep_req_param_t req = {
        .addr_of_interest = new_addr
    };
    esp_zb_zdo_active_ep_req(&req, device_discovery_cb, NULL);
    break;
```

**Network Health Monitoring:**

```c
// Periodically check device connectivity
void network_health_task(void *pvParameters) {
    while (1) {
        for (int i = 0; i < device_count; i++) {
            // Send read attribute command as keepalive
            esp_zb_zcl_read_attr_cmd_t read_cmd = {
                .zcl_basic_cmd.dst_addr_u.addr_short = device_table[i].short_addr,
                .zcl_basic_cmd.dst_endpoint = device_table[i].endpoint,
                .zcl_basic_cmd.src_endpoint = COORDINATOR_ENDPOINT,
                .address_mode = ESP_ZB_APS_ADDR_MODE_16_ENDP_PRESENT,
                .clusterID = ESP_ZB_ZCL_CLUSTER_ID_BASIC,
                .attr_number = 1
            };
            
            esp_zb_lock_acquire(portMAX_DELAY);
            uint8_t seq = esp_zb_zcl_read_attr_cmd_req(&read_cmd);
            esp_zb_lock_release();
            
            // Track response in callback, mark offline if no response after timeout
        }
        
        vTaskDelay(pdMS_TO_TICKS(300000));  // Check every 5 minutes
    }
}
```

**Handling Sleepy Device Issues:**

Your reported issue with third-party sleepy end devices leaving the network stems from:

1. **Parent capacity exhaustion:** Routers have limited child table size
2. **Poll timeout:** Sleepy devices must poll parent within timeout
3. **Parent switching:** Sleepy devices rejoin when parent becomes unreachable
4. **Network configuration mismatch:** Aging timeout conflicts with device sleep patterns

**Solutions:**

```c
// Increase network capacity
esp_zb_overall_network_size_set(100);

// Configure sleepy device tolerance
esp_zb_cfg_t coordinator_cfg = ESP_ZB_ZC_CONFIG();
coordinator_cfg.nwk_cfg.zc_cfg.max_children = 20;  // Increase child capacity
esp_zb_init(&coordinator_cfg);

// For sleepy sensors, ensure they're configured as Sleepy End Devices (not routers)
// and implement proper parent announcement handling
```

**Recommendation:** Use **powered routers** for lights requiring reliable group/scene control and fast responses. Reserve sleepy end devices for low-frequency sensors (door sensors, passive motion detectors) that can tolerate occasional network rejoins.

## Implementation Roadmap

**Phase 1: Foundation (Week 1)**

1. Flash ESP32-H2 with coordinator example (`HA_on_off_switch`)
2. Set up CLI debugging tool on second ESP32-H2
3. Join test lights to network, verify basic control
4. Implement device discovery and tracking

**Phase 2: Circadian Core (Week 2)**

1. Add Time cluster with SNTP synchronization
2. Implement circadian calculation logic with keyframes
3. Create FreeRTOS task for periodic updates
4. Test color temperature transitions on single light

**Phase 3: Multi-Device Control (Week 3)**

1. Configure groups for room-based control
2. Test group-based circadian updates
3. Define and store scenes for circadian phases
4. Implement scene-based transitions

**Phase 4: Sensor Integration (Week 4)**

1. Configure attribute reporting for sensors (temperature, occupancy, ambient light)
2. Implement sensor data handlers
3. Add adaptive logic (ambient light compensation, occupancy-based dimming)
4. Test sensor-triggered adjustments

**Phase 5: Advanced Features (Week 5+)**

1. Implement custom clusters for circadian parameters
2. Add OTA server for remote updates
3. Create CLI commands for configuration
4. Implement network health monitoring
5. Add user override capability via switches

## Critical Warnings and Limitations

**Thread Safety:** Always acquire `esp_zb_lock_acquire()` before calling Zigbee APIs from non-Zigbee tasks. Failure causes crashes and unpredictable behavior.

**Sleepy Device Incompatibility:** Groups and Scenes clusters do NOT work with sleepy end devices. Use powered routers for critical infrastructure.

**Custom Cluster ID Range:** Custom cluster IDs must be ≥ `ESP_ZB_CUSTOM_CLUSTER_ID_MIN_VAL` (check SDK headers for exact value, typically 0xFC00).

**Reporting Slot Allocation:** Configure all reportable attributes during initialization. Adding reporting later may fail with `ESP_ERR_NO_MEM` even with available heap.

**Color Cluster Crash:** Using `esp_zb_color_dimmable_light_ep_create()` for color-temperature-only lights causes crashes when temperature commands received. Manually create color cluster with proper attribute configuration.

**Network Capacity:** Default configuration supports ~64 devices. Call `esp_zb_overall_network_size_set()` before `esp_zb_init()` for larger networks.

**OTA Coordinator Updates:** Updating coordinator firmware via Zigbee OTA disrupts entire network. Use external update mechanism (USB) or implement dual-image bootloader.

**Transition Time Units:** ZCL transition times use units of **100 milliseconds**. A value of 600 = 60 seconds, not 600 seconds.

## Recommended Resources

**Official Documentation:**

- ESP Zigbee SDK Programming Guide: `docs.espressif.com/projects/esp-zigbee-sdk`
- GitHub Examples: `github.com/espressif/esp-zigbee-sdk/tree/main/examples`
- Seeed Studio XIAO ESP32C6 Zigbee Tutorials: Excellent practical guides

**Example Projects:**

- `esp_zigbee_gateway`: Advanced coordinator with multi-endpoint management
- `esp_zigbee_HA/HA_on_off_switch`: Coordinator controlling lights
- `esp_zigbee_ota/ota_server`: OTA server implementation
- `esp_zigbee_customized_devices`: Custom cluster examples

**Development Approach:** Start with existing examples, modify incrementally, test extensively with CLI tool and Wireshark Zigbee sniffer (nRF52840 dongle recommended). Build circadian logic in application layer on proven Zigbee foundation—don't reinvent Zigbee stack behavior.

Your project is **highly feasible** with SoC mode ESP32-H2. The coordinator has ample processing power for managing 20-50 devices with circadian calculations. Focus development effort on application logic (circadian algorithms, sensor fusion, user overrides) rather than Zigbee stack complexity—ESP Zigbee SDK handles the latter excellently.