import time
import pyautogui

# Try import keyboard for media keys; fallback gracefully
try:
    import keyboard as kb
except Exception:
    kb = None

def safe_press(*keys):
    try:
        pyautogui.hotkey(*keys) if len(keys) > 1 else pyautogui.press(keys[0])
    except Exception:
        pass

def volume_up():
    if kb:
        try:
            kb.send('volume up')
            return
        except Exception:
            pass
    # fallback: try OS-agnostic nudges (may not change system volume)
    safe_press('ctrl', 'up')

def volume_down():
    if kb:
        try:
            kb.send('volume down')
            return
        except Exception:
            pass
    safe_press('ctrl', 'down')

def play_pause():
    # Many players map to space
    safe_press('space')

def next_tab():
    safe_press('ctrl', 'tab')

def prev_tab():
    safe_press('ctrl', 'shift', 'tab')

def scroll_up(amount=500):
    try:
        pyautogui.scroll(amount)
    except Exception:
        pass

def scroll_down(amount=500):
    try:
        pyautogui.scroll(-amount)
    except Exception:
        pass

def left_click():
    try:
        pyautogui.click()
    except Exception:
        pass

def move_mouse(x_px, y_px):
    try:
        pyautogui.moveTo(x_px, y_px, duration=0.0)
    except Exception:
        pass
