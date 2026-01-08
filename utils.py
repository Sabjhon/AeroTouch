import numpy as np
from collections import deque

class EWMA2D:
    def __init__(self, alpha=0.25):
        self.alpha = alpha
        self.v = None
    def update(self, x, y):
        p = np.array([x, y], dtype=float)
        if self.v is None:
            self.v = p
        else:
            self.v = self.alpha * p + (1 - self.alpha) * self.v
        return tuple(self.v.tolist())

def distance(p1, p2):
    return np.hypot(p1[0]-p2[0], p1[1]-p2[1])

def moving_direction(points, min_len=5):
    """Return 'left', 'right', or None based on recent center movement."""
    if len(points) < min_len:
        return None
    xs = [p[0] for p in points]
    dx = xs[-1] - xs[0]
    if abs(dx) < 0.08:  # normalized units
        return None
    return 'right' if dx > 0 else 'left'

class RingBuffer:
    def __init__(self, size=10):
        self.size = size
        self.data = deque(maxlen=size)
    def add(self, item):
        self.data.append(item)
    def values(self):
        return list(self.data)
