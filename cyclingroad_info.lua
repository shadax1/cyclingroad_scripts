function frames_to_time(frames)
    if frames ~= -1 then
        total_seconds = frames / 60
        seconds = math.floor(total_seconds)
        milliseconds = math.floor((total_seconds - seconds) * 1000)
        return string.format("%d.%03d", seconds, milliseconds)
    else
        return 0.0
    end
end

mem_frame_counter = 0x22E0
mem_challenge_flag = 0x03AB54
mem_challenge_bonks = 0x03AB55
mem_challenge_judge = 0x001D00 --0x0201CB 0x001BC0

challenge_started = "NO"
challenge_frames = 0
challenge_lag = 0

set_lag_to_0 = false

while true do
    if memory.readbyte(mem_challenge_flag, "EWRAM") == 1 then
        if set_lag_to_0 == false then
            emu.setlagcount(0)
            set_lag_to_0 = true
            challenge_frames = -1
        end

        if memory.readbyte(mem_challenge_judge, "EWRAM") == 0 then
            challenge_frames = challenge_frames + 1
            challenge_lag = emu.lagcount()
            challenge_started = "YES"
        end
    else
        challenge_frames = 0
        challenge_started = "NO"
        set_lag_to_0 = false
    end
    gui_str = "Cycling Road Challenge: " .. challenge_started .. "\n" ..
            "Frames: " .. challenge_frames .. "\n" ..
            "Time: " .. frames_to_time(challenge_frames) .. "\n" ..
            "Bonks: " .. memory.readbyte(mem_challenge_bonks, "EWRAM") .. "\n" ..
            "Lag: " .. challenge_lag

    gui.text(0, 0, gui_str)
    emu.frameadvance()
end
