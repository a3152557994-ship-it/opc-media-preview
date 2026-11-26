# ==============================================================================
# COZY FROST — Drop-In Ren'Py GUI Override (cozy_frost_gui.rpy)
# Drop the `CozyFrost_Pro/` folder into your project's `game/` directory,
# then place this file in `game/` to apply Cozy Frost UI & Audio immediately!
# ==============================================================================

init -1 python:
    _cf = "CozyFrost_Pro/"

# Frosted Visual Novel Dialogue Box & Nameplate (9-slice Frame margins included)
define gui.textbox_background = Frame("CozyFrost_Pro/UI/Panels/vn_dialogue_box_frosted.png", 56, 56, 56, 56)
define gui.namebox_background = Frame("CozyFrost_Pro/UI/Panels/vn_nameplate_tag.png", 36, 20, 36, 20)

# Choice Buttons (Idle & Warm Peach Hover)
define gui.choice_button_idle_background = Frame("CozyFrost_Pro/UI/Panels/vn_choice_normal.png", 44, 32, 44, 32)
define gui.choice_button_hover_background = Frame("CozyFrost_Pro/UI/Panels/vn_choice_hover.png", 44, 32, 44, 32)

# Primary Buttons (Swap `matcha` to `cream` or `peach` for instant theme change!)
define gui.button_idle_background = Frame("CozyFrost_Pro/UI/Buttons/btn_matcha_normal.png", 48, 40, 48, 46)
define gui.button_hover_background = Frame("CozyFrost_Pro/UI/Buttons/btn_matcha_hover.png", 48, 40, 48, 46)
define gui.button_selected_background = Frame("CozyFrost_Pro/UI/Buttons/btn_matcha_pressed.png", 48, 40, 48, 46)
define gui.button_insensitive_background = Frame("CozyFrost_Pro/UI/Buttons/btn_matcha_disabled.png", 48, 40, 48, 46)

# Settings Sliders & Bars
define gui.slider_left_bar = Frame("CozyFrost_Pro/UI/Controls/slider_fill_matcha.png", 16, 12, 16, 12)
define gui.slider_right_bar = Frame("CozyFrost_Pro/UI/Controls/slider_track.png", 16, 12, 16, 12)
define gui.slider_thumb = "CozyFrost_Pro/UI/Controls/slider_knob.png"

# Cozy Warm Typography Palette
define gui.text_color = "#543b2e"
define gui.name_text_color = "#ffffff"
define gui.accent_color = "#c46652"
define gui.hover_color = "#4e7c46"

# Seamless Beat-Matched BGM & Tactile UI SFX
define config.main_menu_music = "CozyFrost_Pro/Audio/BGM/01_Morning_Matcha_Cafe_Loop.ogg"
define config.button_hover_sound = "CozyFrost_Pro/Audio/SFX/02_ui_hover_wood.wav"
define config.button_activate_sound = "CozyFrost_Pro/Audio/SFX/01_ui_pop_soft.wav"
