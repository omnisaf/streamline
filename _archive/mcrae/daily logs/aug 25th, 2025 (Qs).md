Working on converting *HA_temperature_sensor* project from default example to one with extra humidity cluster and using external temp sensor, when doing esp_zb_cluster_add_attr: "
## Common ESP-IDF Zigbee Access Types:

<error type> esp_zb_cluster_add_attr(esp_zb_attribute_list_t *attr_list, uint16_t cluster_id, uint16_t attr_id, uint8_t attr_type, uint8_t attr_access, void *value_p)

- `ESP_ZB_ZCL_ATTR_ACCESS_READ_ONLY` - Read-only attributes
- `ESP_ZB_ZCL_ATTR_ACCESS_READ_WRITE` - Read/write attributes
- `ESP_ZB_ZCL_ATTR_ACCESS_REPORTING` - Can be included in reports
- `ESP_ZB_ZCL_ATTR_ACCESS_SCENE` - Used for scene-capable attributes (not needed here)

The original suggestion was incorrect - `ESP_ZB_ZCL_ATTR_ACCESS_SCENE` is for attributes that can be saved/recalled in lighting scenes, which doesn't apply to sensor readings.

"
Questions: 
1. what is uint8_t variable ? 
2. what is access scene ? 