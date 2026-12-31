# Taste gate — no bland, no staring talkies, no dance machines
Run before generating AND before delivery:
1. Plan CSV (start,end,type,event) -> `tools/c11/taste_gate` must PASS.
   Fails: sing hold >3s/one line, shot <=0.25s, unnamed event, same type 3x.
2. `smoothness_gate VIDEO` + `duplicate_audit VIDEO` + `scene_inventory CLIPS...`
3. Director checklist: opening 3s interlude -> sing to viewer; first lyric shown;
   montage only over worst/cover, never best lipsync; every clip once;
   lyric noun named per coverage shot; blocky hands, likeness in ref only;
   kinetic lyrics present, never double-burned; native frames, no underwater mush.
Bland is the failure. If taste_gate fails, fix plan, do not generate.
