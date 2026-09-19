loaded a fresh unchanged version of the esp-zigbee-sdk to keep on aladin; a fresh one and one that can be edited.

discovered command line example that needs to be explored

https://docs.espressif.com/projects/esp-zigbee-sdk/en/latest/esp32/developing.html
needs to be gone through again, debugging, and section before that

**DOOR SENSOR PROJ EX:**

found this one example that configures the esp32 light endpoint but programmed to have sleepy end behavior where it only wakes up once every 10 seconds. this was bound to an esp switch receiver program loaded on another micro, the same base program we used to try to bind the door sensor device. Thus, the switch receiver program should be able to connect to sleepy end devices; although the sleepy end micro could be slightly different, since it doesn't send signals like the door sensor does, it wakes up once every 10 seconds to receive signals. I also tried to connect a SONOFF SNZB-03 motion sensor which didn't work, it also left in a similar way after a while. so potentially the issue isn't the fact it's sleepy end. (although the motion sensor is also a sleepy end device i think).

CLAUDE: thinks it found the issue because of one line that had 0xffff and endpoint 255
->ask about the other short add and endpoint of the other device that wasn't like that
->ask it to apply this change to the other code for the door sensor and see if that works

1) on home assistant there is more info about the sensor specifics, "lumi sensor model" look into that, and ask about specific door sensor connecting protocol documentation again 
2) Wtf is ***"Trust Centre"*** (ESP_ZB_ZDO_SIGNAL_DEVICE_AUTHORIZED = 0x2f, in esp zdo common.
3) **try connecting a powered light zigbee device to the switch coordinator; try with both the endpoint micro + external 3rd party zigbee light; than you'll know whether issues are stemming from battery sleepy devices, 3rd party in general, or the fact it's multiple devices?**
4) thermostat example is specifically an example where the receiver receives data from end point instead of sending signals, so potentially that might work?? look into it 

*** device was the AQUARA, not SNZ-04 or whatever: https://www.zigbee2mqtt.io/devices/MCCGQ11LM.html -> seconds seconds push, followed by light taps after once a second works ****

sigh no clue why it worked that one full day but oh well. keep in mind it did once

"I (487) ESP_ZB_DOOR_READER: ZDO signal: ZDO Config Ready (0x17), status: ESP_FAIL" look into this line that appears with modified switch project


-------------------------------------------------------------------

IN GENERAL:

analysis of other examples and what they could provide, esp the command line tools project
show this to venkat: "https://docs.espressif.com/projects/esp-zigbee-sdk/en/latest/esp32/production.html"
-> also elsewhere on that documentation highlights debugging mode + package sniffer?

"W (507) rmt: channel resolution loss, real=10666666" ??
"W (399) spi_flash: Detected size(4096k) larger than the size in the binary image header(2048k). Using the size in the binary image header."


