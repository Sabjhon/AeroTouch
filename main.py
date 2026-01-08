import cv2, time, math
import numpy as np

import mediapipe as mp
from gestures import parse_hand, classify_gesture
from utils import EWMA2D, distance, RingBuffer, moving_direction
from hud import draw_hud, draw_cursor
import actions as act

# Optional voice feedback
try:
    import pyttsx3
    tts = pyttsx3.init()
    def say(msg):
        try:
            tts.say(msg); tts.runAndWait()
        except Exception:
            pass
except Exception:
    def say(msg): pass

def norm_to_px(nx, ny, width, height):
    return int(nx * width), int(ny * height)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError('Cannot open camera 0')

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(model_complexity=0, max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5)
    mp_draw = mp.solutions.drawing_utils

    cursor_filter = EWMA2D(alpha=0.25)
    center_buf = RingBuffer(size=8)

    last_swipe_time = 0
    action_cooldown = 0.6  # seconds
    last_action_label = None
    cursor_mode = True

    prev_time = time.time() 
    fps = 0.0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res = hands.process(frame_rgb)

        gesture = None
        action_label = None

        if res.multi_hand_landmarks and res.multi_handedness:
            lm = res.multi_hand_landmarks[0]
            handedness_label = res.multi_handedness[0].classification[0].label  # 'Left'/'Right'

            # Parse hand
            state = parse_hand(lm.landmark, handedness_label)

            # Index fingertip and thumb tip for pinch & cursor
            ix, iy = lm.landmark[8].x, lm.landmark[8].y
            tx, ty = lm.landmark[4].x, lm.landmark[4].y
            pinch_dist = math.hypot(ix - tx, iy - ty)

            # Track center for swipe
            center_buf.add(state.center)
            swipe = moving_direction(center_buf.values(), min_len=6)

            g = classify_gesture(state, pinch_dist)
            gesture = g

            # Cursor control when INDEX_ONLY
            if g == 'INDEX_ONLY' and cursor_mode:
                x_px, y_px = norm_to_px(ix, iy, w, h)
                sx, sy = cursor_filter.update(x_px, y_px)
                draw_cursor(frame, sx, sy)
                act.move_mouse(sx, sy)
                action_label = 'Move cursor'

            # Pinch => click
            now = time.time()
            if g == 'PINCH' and (now - (last_swipe_time)) > 0.15:
                act.left_click()
                action_label = 'Left click'
                last_swipe_time = now

            # Open/Fist => Scroll
            if g == 'OPEN_PALM':
                act.scroll_up(200)
                action_label = 'Scroll up'
            elif g == 'FIST':
                act.scroll_down(200)
                action_label = 'Scroll down'

            # V sign => Play/Pause
            if g == 'V_SIGN' and (time.time() - last_swipe_time) > action_cooldown:
                act.play_pause()
                action_label = 'Play/Pause'
                say('play pause')
                last_swipe_time = time.time()

            # Thumbs up/down: infer by center vertical movement direction
            if g == 'THUMB_ONLY' and swipe is None:
                # Use vertical change based on last two centers
                values = center_buf.values()
                if len(values) >= 2:
                    dy = values[-1][1] - values[-2][1]
                    if dy < -0.01 and (time.time() - last_swipe_time) > action_cooldown:
                        act.volume_up()
                        action_label = 'Volume up'
                        say('volume up')
                        last_swipe_time = time.time()
                    elif dy > 0.01 and (time.time() - last_swipe_time) > action_cooldown:
                        act.volume_down()
                        action_label = 'Volume down'
                        say('volume down')
                        last_swipe_time = time.time()

            # Swipes => Tabs
            if swipe and (time.time() - last_swipe_time) > action_cooldown:
                if swipe == 'right':
                    act.next_tab()
                    action_label = 'Next tab'
                    say('next tab')
                elif swipe == 'left':
                    act.prev_tab()
                    action_label = 'Previous tab'
                    say('previous tab')
                last_swipe_time = time.time()

            # Draw hand landmarks
            mp_draw.draw_landmarks(frame, lm, mp_hands.HAND_CONNECTIONS)

        # FPS calc
        now = time.time()
        fps = 0.9*fps + 0.1*(1.0 / max(1e-6, now - prev_time))
        prev_time = now

        draw_hud(frame, gesture, action_label or last_action_label, cursor_mode, fps)
        if action_label:
            last_action_label = action_label

        cv2.imshow('Virtual Control Panel', frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('m'):
            cursor_mode = not cursor_mode

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
