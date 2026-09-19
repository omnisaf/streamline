header files:
- `driver/gpio.h` → core GPIO driver functions
    
- `esp_log.h` → logging (optional, but helpful for debugging)
    
- `FreeRTOS` headers → for using delays (`vTaskDelay()`)

[[ISR and FreeRTOS]]

bool switch_driver_init(switch_func_pair_t *button_func_pair, uint8_t button_num, esp_switch_callback_t cb)
**CALL BACK FUNCTION: in temp sensor example, button press causes callback**