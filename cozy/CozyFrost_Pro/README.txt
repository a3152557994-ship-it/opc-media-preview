COZY FROST — Complete Visual Novel & Cozy RPG UI + Adaptive Audio Guide (100% Free / $0+ PWYW)
==============================================================================================

Thank you for downloading the complete COZY FROST v1.0 kit!
100% Free ($0+ Pay What You Want) for unlimited commercial & indie games.

----------------------------------------------------------------------------------------------
🛠️ 100% Free for Commercial Games! Need matching custom adaptive loops, foley SFX, or full UI
skinning tailored to your Steam / Mobile release?
Commission a fast-turnaround custom pack → a3152557994@gmail.com

☕ Love using Cozy Frost in your project? Voluntary tips ($3 / $5 on itch.io or via Creem
Supporter) keep more lossless, zero-paywall indie kits coming!
----------------------------------------------------------------------------------------------

CONTENTS (All 60 UI PNGs + 20 WAV SFX + 3 WAV/OGG/MP3 BGM Loops + 3 Dialogue Ducking Stems + 2 1080p BGs):
- UI/Buttons/             : 12 PNGs (3 themes x 4 states: normal/hover/pressed/disabled)
- UI/Controls/            : 12 PNGs (sliders, toggles, checkboxes, dropdown, HP/stamina bars)
- UI/Panels/              : 12 PNGs (dialogue box, nameplate, choices, modal, slots, HUD, toast, tooltip, tabs)
- UI/Icons/               : 24 PNGs (128x128 2x Retina transparent icons)
- Audio/SFX/              : 20 WAVs (48kHz 16-bit stereo tactile UI sound effects)
- Audio/BGM/              : 3 beat-matched zero-gap loops (48kHz 16-bit Lossless .wav + .ogg + .mp3)
- Audio/BGM_Dialogue_Layers/ : 3 phase-locked 1.8kHz gentle lowpass + -3dB mid-ducked dialogue stems (.wav + .ogg)
- Backgrounds/            : 2 painterly 1920x1080 cozy scenes
- Engine_Templates/       : Drop-in Ren'Py `cozy_frost_gui.rpy`, Godot 4 `.tres` Theme & Unity 9-Slice Spec
- Demo/                   : Offline playable HTML5 preview (open index.html)

RECOMMENDED 9-SLICE MARGINS (Godot NinePatchRect / Unity Sprite Editor / Ren'Py Frame):
- btn_* (540x124)                  : Left 48, Right 48, Top 40, Bottom 46
- vn_dialogue_box_frosted (1480x320): Left 56, Right 56, Top 56, Bottom 56
- vn_choice_* (920x96)             : Left 44, Right 44, Top 32, Bottom 32
- modal_settings_window (1040x720) : Left 56, Right 56, Top 112, Bottom 56
- toast_banner (680x96)            : Left 48, Right 48, Top 32, Bottom 32
- tooltip_card (460x240)           : Left 36, Right 36, Top 80, Bottom 36
- bar_frame (440x56)               : Left 24, Right 24, Top 16, Bottom 16

DYNAMIC DIALOGUE DUCKING TIP (Ren'Py / Godot 4 / Unity):
- Every track in `Audio/BGM_Dialogue_Layers/` has the EXACT same sample count & 0.00ms phase alignment
  as its main stem in `Audio/BGM/` (circular zero-phase 1.8kHz lowpass + -3dB midrange ducking).
- Crossfade between Main and `Dialogue_Soft` when opening VN dialogue boxes, shops, or settings menus
  for AAA distraction-free text reading!

REN'PY DROP-IN SNIPPET (paste into game/gui.rpy):
    define gui.textbox_background = Frame("UI/Panels/vn_dialogue_box_frosted.png", 56, 56)
    define gui.namebox_background = Frame("UI/Panels/vn_nameplate_tag.png", 36, 20)
    define gui.choice_button_idle_background = Frame("UI/Panels/vn_choice_normal.png", 44, 32)
    define gui.choice_button_hover_background = Frame("UI/Panels/vn_choice_hover.png", 44, 32)
    define config.main_menu_music = "Audio/BGM/01_Morning_Matcha_Cafe_Loop.ogg"

GODOT 4 TIP:
- Import `.ogg` or `48kHz 16-bit .wav` BGM files with "Loop" enabled in the Import dock for zero-gap playback.
- Import `.png` files with Filter = Linear and use NinePatchRect with the margins above.
