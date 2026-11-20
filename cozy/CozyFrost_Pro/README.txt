COZY FROST PRO — Quick Engine Setup & 9-Slice Guide
===================================================

CONTENTS (60 UI PNGs + 20 WAV SFX + 3 Seamless OGG/MP3 BGM Loops + 2 1080p BGs):
- UI/Buttons/   : 12 PNGs (3 themes x 4 states: normal/hover/pressed/disabled)
- UI/Controls/  : 12 PNGs (sliders, toggles, checkboxes, dropdown, HP/stamina bars)
- UI/Panels/    : 12 PNGs (dialogue box, nameplate, choices, modal, slots, HUD, toast, tooltip, tabs)
- UI/Icons/     : 24 PNGs (128x128 2x Retina transparent icons)
- Audio/SFX/    : 20 WAVs (48kHz stereo tactile UI sound effects)
- Audio/BGM/    : 3 beat-matched seamless loops (.ogg for engines + .mp3 preview)
- Backgrounds/  : 2 painterly 1920x1080 cozy scenes
- Demo/         : Offline playable HTML5 preview (open index.html)

RECOMMENDED 9-SLICE MARGINS (Godot NinePatchRect / Unity Sprite Editor / Ren'Py Frame):
- btn_* (540x124)                  : Left 48, Right 48, Top 40, Bottom 46
- vn_dialogue_box_frosted (1480x320): Left 56, Right 56, Top 56, Bottom 56
- vn_choice_* (920x96)             : Left 44, Right 44, Top 32, Bottom 32
- modal_settings_window (1040x720) : Left 56, Right 56, Top 112, Bottom 56
- toast_banner (680x96)            : Left 48, Right 48, Top 32, Bottom 32
- tooltip_card (460x240)           : Left 36, Right 36, Top 80, Bottom 36
- bar_frame (440x56)               : Left 24, Right 24, Top 16, Bottom 16

REN'PY DROP-IN SNIPPET (paste into game/gui.rpy):
    define gui.textbox_background = Frame("UI/Panels/vn_dialogue_box_frosted.png", 56, 56)
    define gui.namebox_background = Frame("UI/Panels/vn_nameplate_tag.png", 36, 20)
    define gui.choice_button_idle_background = Frame("UI/Panels/vn_choice_normal.png", 44, 32)
    define gui.choice_button_hover_background = Frame("UI/Panels/vn_choice_hover.png", 44, 32)
    define config.main_menu_music = "Audio/BGM/01_Morning_Matcha_Cafe_Loop.ogg"

GODOT 4 TIP:
- Import .ogg BGM files with "Loop" enabled in the Import dock for zero-gap playback.
- Import .png files with Filter = Linear and use NinePatchRect with the margins above.
