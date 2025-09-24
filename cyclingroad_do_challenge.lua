function hold_button(input, frames)
	for i = 1, frames, 1 do
		joypad.set(input)
		emu.frameadvance()
	end
end

mem_pokenav = 0x16C6
mem_frame_counter = 0x22E0
mem_challenge_flag = 0x03AB54
mem_challenge_bonks = 0x03AB55
savestate_slot = 1

start = 1
delay = 0

console.clear()
savestate.loadslot(savestate_slot)
while true do
	if start == 1 then
		for i = 1, delay, 1 do --wait for "delay" amount of frames
			emu.frameadvance()
		end
		hold_button({Down=true}, 1) --go from lobby to cycling road
		start = 0
	else
		emu.frameadvance()
	end

	if memory.readbyte(mem_challenge_flag, "EWRAM") == 1 then --if challenge starts
		emu.setlagcount(0) --reset lag frame counter
		local frame = memory.read_u32_le(mem_frame_counter, "IWRAM")

		--enter inputs required to go to the end of the cycling road
		hold_button({Right=true}, 36)
		hold_button({Up=true}, 30)
		hold_button({Right=true}, 20)
		hold_button({Down=true}, 84)
		hold_button({Left=true}, 58)
		hold_button({Down=true}, 100)
		hold_button({Right=true}, 21)
		hold_button({Down=true}, 88)
		hold_button({Right=true}, 43)
		hold_button({Down=true}, 70)

		--log the proper message
		if memory.readbyte(mem_pokenav, "IWRAM") == 1 then
			console.log(frame, delay, "N/A", "POKENAV")
		elseif memory.readbyte(mem_challenge_bonks, "EWRAM") == 0 then
			console.log(frame, delay, emu.lagcount(), memory.readbyte(mem_challenge_bonks, "EWRAM"))
		else
			console.log(frame, delay, "N/A", "BONKED")
		end

		savestate.loadslot(savestate_slot)
		delay = delay + 1
		start = 1
	end
end
