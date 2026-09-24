
![[projects/capstone/refs/idea-sketch-2026-09-23.pdf]]

Available hardware: 
Look at 'Resonnce LX Signal Diagram' in refs, shows the hardware available for us at Resonnce 
and potential support from our lighting guy / a different guy in the community who programs alot of DIY audio reactive visuals to do projection 
*also please reference all course files under projects/fall-2026/4OI6A-design

Basically project would be creating an interface where we can control lighting fixtures from laptop or microcontroller, and then get really innovative with the different inputs and processing we do to then send lighting output; such that on nights where no lighting tech is available, system can still do a good job by itself. 

We are all final year mcmaster ECE students, we have decent knowledge on ADC, DSP, freq and signal processing stuff but not alot. 

First would be understanding and setting up a baseline system where we can successfully interface the any lighting system through a laptop or microcontroller, and run simple algorithms through audio capture.

the innovation comes through our own software / controller we build after DIY. Alot of possibilities can stem after this, which need to be sorted and balanced choosing what to develop and integrate. Potentially light colour can be chosen based on song mood which could be something taught to system through ML (to earn to identify song mood). Need to understand how to  balance the combinations of factual quantifyable info and things such as BPM, extractable freq features, ect vs unquantifiable things like mood.

Softwares and hardwares that exist to achieve all of this already exist, but can be really expensive. need to find the cheapest implementation possible, and the value comes with the fact we can work on the software, input processing ect and be creative as we want, add modules ect

my vision for this would be, hypermodularity. 
essentially, system at baseline, can produce a decent output that somewhat gives a good audio reactive experience through simplest input, for example ONLY laptop external mic.
however, through more and more data being given; Mixer audio direct line, CDJ data (imagine reactivity to actual DJ controls such as effects being applied for example), turning on ML training data that examines track mood and chooses appropriate colours, ect
imagine the system can also perform better given it applies analysis on potential songs before hand; if it can pre-analyze songs have the perfect light show created for that song; even if that data doesn't exist for all songs, it can still perform well for new songs it hasn't heard before through live processing but identify when it hears a song it already has data on and has "created a show" for that already, creating highlight moments at times (and the identification of songs like that either from detecting the song being played or because it is actually given CDJ data). however, if it for example has pre-analyzed / generated light show for a track that;s originally at 124 bpm, but DJ is playing it at 135 bpm. Either through audio bpm detection or cdj data, it remaps the visuals to fit the speed of the track being played. another thing: human AI compatibility 

That is hypermodularity when it comes to inputs, but potentially also hypermodularity when it comes to output; output maps to / rescales to any hardware setup seamlessly; either a super DIY setup with cheap LED strips, or a club set up with light heads, moving heads, lasers, ect. this one sees harder to achieve, probably some crazy math and algorithms. Baseline development for this project though would probably be either LED strip or just the setup we currently have at resonnce (shown in diagram) and then hopefully we can achieve this output mapping.

the other potentially standout feature would be Seamless AI x Human combined input; imagine software can pre-analyze a track and can generate a baseline set of visuals that match pretty well using feature extracting / song analyzing algorithms, frequency features, ML detection of mood / melodic elements, transients, melodic patterns, ect ect, but human can go in and edit and tune certain parts of the pre-generated lightshow. it's the same thing as for example pre-generating a paragraph or essay or piece of text and then going in and editing and fine tuning it; saving time by generating the baseline and fine tuning it instead of working from scratch. 

some more overall insight: for the perfect lighting shows, they are created from scratch by completely timecoding a pre-recorded set; that's the issue though, it ends up being a pre-recorded set where the DJ can't have creativity and overall just unrealistic to actually pre-record a set and then timecode it. but here perfection is not needed; either with little input and all live processing which can still produce a solid output; or some pre analysis, mapped midi inputs, setting up timecoding for certain tracks specifically, ect this allows not only to save ALOT of time but also still maintain creativity

NEEDS: need to approach this project still in a way that maps to the capstone course and the requirements of the course
in a cheap DIY way
need to think of other potential use cases / learning motivations for this project and the research / implementation of it OUTSIDE of entertainment; many capstone projects are projects, products, research that can improve people's lives or have some major industrial application wheras.