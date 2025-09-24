# cyclingroad_scripts
Scripts used for the highly scientific study of Pokémon Gen 3's inconsistent times of the Cycling Road Challenge

## Lua scripts
I made and used the following scripts in Bizhawk's (2.9.1) Lua console.

`cyclingroad_info.lua` displays all the relevant info related to the cycling road challenge.

`cyclingroad_do_challenge.lua` will do the challenge over and over with a frame delay value incrementing by 1 after each attempt. If you want to use it, drop a save state right at the entrance of the cycling road. Change the save state number in line 12 and run the script. After each attempt, the script logs:

- the frame on which the challenge started
- the frame delay value
- the amount of lag frames
- the amount of bonks

## Manim
`manim_tables.py` contains the code used to generate all the tables seen in the video.
