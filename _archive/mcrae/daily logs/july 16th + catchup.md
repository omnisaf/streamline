stopped logging for a while but some stuff that happened:
-got both coordinator and endpoint zigbee examples to run
-learned how to JTAG debug in order to understand the programs on a deeper level so that this knowledge can be appleid to custom applications
-re did full ESP-IDF setup on my personal mac to increase speed of development (much faster on my mac)
-did multiple lightbox testings for edge-lit lightboxes requested by andreas, measuring spot distribution and spread by CCT and lumens with lumetra using gigaoptic spectrometer 
-took some time off

***Today:***
-made alot of progress in re-familiarizing myself with the quirks of low level C++ programming, especially on mac:
* setting up Cmake directories, build paths, navigating terminal paths and command line tools (such as cloning github repos of neccesary component drivers into project component folders); specifically esp-idf-lib has temp sensor and OLED screen
* explored github copilot which will assist me in the programming process and speed later on
* got a better feel for https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-guides/build-system.html#start-a-new-project
* set up a monitor for my mac
* integrated and explored the dht22 driver needed to redo the temp sensor setup with the esp32-h2 and esp-idf 

overall, although i set up esp-idf and successfully compiled and ran a few examples a few while, today and I actually started to get a hang of certain tools within vscode, compiling, esp-idf, or understood important concepts, overall getting a better feel for things and ready to quickly develop this temp sensor example again now and than move onto even more challenging higher level customs programs we will have to do 