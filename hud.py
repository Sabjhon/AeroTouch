import cv2
import time

def draw_hud(frame, gesture:str, action:str, mode_cursor:bool, fps:float):
    h, w = frame.shape[:2]
    # Top bar
    cv2.rectangle(frame, (0,0), (w, 60), (0,0,0), -1)
    cv2.putText(frame, 'Virtual Laptop Control Panel', (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255,255,255), 2, cv2.LINE_AA)

    # Status panel
    panel_y = h - 120
    cv2.rectangle(frame, (0, panel_y), (w, h), (0,0,0), -1)
    cv2.putText(frame, f'Gesture: {gesture or "-"}', (10, panel_y+35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2, cv2.LINE_AA)
    cv2.putText(frame, f'Action:  {action or "-"}', (10, panel_y+70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2, cv2.LINE_AA)
    cv2.putText(frame, f'Cursor mode: {"ON" if mode_cursor else "OFF"}  |  FPS: {fps:.1f}', (10, panel_y+105), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200,200,200), 1, cv2.LINE_AA)

    # Help hints
    help_x = w - 360
    cv2.putText(frame, 'HINTS:', (help_x, panel_y+25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (180,180,255), 1, cv2.LINE_AA)
    cv2.putText(frame, 'Index only = cursor', (help_x, panel_y+45), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180,180,255), 1, cv2.LINE_AA)
    cv2.putText(frame, 'Pinch = click', (help_x, panel_y+65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180,180,255), 1, cv2.LINE_AA)
    cv2.putText(frame, 'Open = scroll up | Fist = scroll down', (help_x, panel_y+85), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180,180,255), 1, cv2.LINE_AA)

def draw_cursor(frame, x, y):
    cv2.circle(frame, (int(x), int(y)), 8, (0, 255, 255), -1)
    cv2.circle(frame, (int(x), int(y)), 20, (0, 120, 255), 2)
