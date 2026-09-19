[[ESP fundementals]]

https://claude.ai/public/artifacts/ed5a375f-63dd-44f0-958a-93688042f16e

Thinking Point / Question: So far I've been making "end devices" with esp32h2, however end devices usually are battery powered and not routers, however the esp32h2s are powered through usb c, thus are they routers or end devices? 

this device could be wall plug powered or battery through usb-c? 

ALSO: this device is relevant mostly for night time: should it go into deep sleep during day? 

---

[[Zigbee Fundementals]]

-> ZIGBEE REPORTING: there are zigbee "attribute command reporting" features, however, our implementation just sets up a reporting configuration which the zigbee stack does automatically: ### **Attribute Reporting** _(Most important answer)_

**Your code DOES have attribute reporting!** Look at line ~440 in your `configure_attribute_reporting()` function. You're using the modern, elegant approach:

1. You configure reporting once with `esp_zb_zcl_update_reporting_info()`
2. When you update attributes with `esp_zb_zcl_set_attribute_val()`, the Zigbee stack **automatically** sends reports
3. No manual "send report" commands needed!

This is better than older examples that manually send reports. The stack handles everything for you - detects changes, respects min/max intervals, and sends reports automatically. ##

------

Qs:
-thread-safe communication? (ISR routine comments) and what does this have to do with
the zb_lock thing before calling APIs
-what is a zigbee callback
-glitch filter -> esp version? + does software debouncing do the same thing?
-our implementation uses the "Occupancy" cluster (occupied or not occupied) is this the same as binary input?
-does the Basic cluster have 2 mandatory attributes with the option to add more, wheras the indentify and occupancy sensing cluster just have their standard attributes and we didn't add any?
-why is our occupancy sensing type defined as PIR (passive infered)? what does actually listing your endpoint as an occupancy sensing endpoint entail or the occupancy sensor type, does that matter?
-wtf is partitions table

todo:
1. go through attribute list, cluster list, ect building code process and understand some more
2. learn to use step through debugger
3. esp_zigbee_type has the data models for cluster list, attribute list, ect. create documentation with these
4. understand the GPIO fundamentals a bit more; clearly illustrate active low switch, create an interrupt version of simple pressure pad example next to the polling version

