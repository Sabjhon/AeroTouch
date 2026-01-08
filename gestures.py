from dataclasses import dataclass
from typing import Dict, Tuple, Optional

@dataclass
class HandState:
    fingers: Dict[str, bool]  # thumb, index, middle, ring, pinky
    center: Tuple[float, float]  # normalized (0..1) in x,y
    handedness: str  # 'Left' or 'Right'

def _is_extended(y_tip, y_pip, is_thumb=False, x_tip=None, x_ip=None, handedness='Right'):
    if is_thumb:
        # For thumb, compare x coordinates instead of y (varies with handedness)
        if handedness == 'Right':
            return x_tip > x_ip  # right thumb extends to the right
        else:
            return x_tip < x_ip  # left thumb extends to the left
    return y_tip < y_pip  # smaller y = higher in image => extended

def parse_hand(landmarks, handedness_label) -> HandState:
    # landmarks: list of 21 normalized landmarks, each has x,y
    lm = landmarks
    x = [p.x for p in lm]
    y = [p.y for p in lm]

    fingers = {}
    # Indices from MediaPipe
    tips = {'thumb': 4, 'index': 8, 'middle': 12, 'ring': 16, 'pinky': 20}
    pips = {'index': 6, 'middle': 10, 'ring': 14, 'pinky': 18}
    # Thumb uses IP joint 3
    fingers['thumb'] = _is_extended(y[4], y[3], True, x_tip=x[4], x_ip=x[3], handedness=handedness_label)
    for name in ['index','middle','ring','pinky']:
        fingers[name] = _is_extended(y[tips[name]], y[pips[name]])

    cx, cy = x[9], y[9]  # approximate center (MCP of middle finger)
    return HandState(fingers=fingers, center=(cx, cy), handedness=handedness_label)

def classify_gesture(state: HandState, pinch_dist: float, pinch_thresh: float = 0.06) -> Optional[str]:
    f = state.fingers
    # Basic shapes
    all_open = all(f.values())
    all_closed = not any(f.values())
    index_only = f['index'] and not (f['middle'] or f['ring'] or f['pinky'] or f['thumb'])
    v_sign = f['index'] and f['middle'] and not (f['ring'] or f['pinky'])  # thumb can vary

    # Pinch detection
    if pinch_dist < pinch_thresh and f['index']:
        return 'PINCH'

    if index_only:
        return 'INDEX_ONLY'
    if all_open:
        return 'OPEN_PALM'
    if all_closed:
        return 'FIST'
    if v_sign:
        return 'V_SIGN'

    # Thumbs up/down heuristic: thumb extended, others folded
    if f['thumb'] and not (f['index'] or f['middle'] or f['ring'] or f['pinky']):
        # Use center movement in Y to decide up/down (handled in main with recent buffer)
        return 'THUMB_ONLY'

    return None
