"""A small simulated drone: a point that moves in metres around its take-off spot. No radio, no autopilot, no hardware."""
import math

SPEED, CLIMB, TICK = 12.0, 4.0, 1.0  # m/s, m/s, s


class Drone:
    def __init__(self) -> None:
        self.x = self.y = self.alt = 0.0
        self.home = (0.0, 0.0)
        self.armed = self.crashed = False
        self.path = [(0.0, 0.0)]

    # what an agent can call ------------------------------------------------------------------------------
    def telemetry(self) -> dict:
        return {"x": round(self.x), "y": round(self.y), "alt": round(self.alt), "armed": self.armed,
                "home": self.home, "crashed": self.crashed}

    def takeoff(self, alt: float) -> str:
        self.armed = True
        return self._climb(alt)

    def fly_to(self, x: float, y: float, alt: float) -> str:
        if self.crashed or not self.armed or self.alt <= 0:
            return "not flying"
        self._climb(alt)
        while (d := math.hypot(x - self.x, y - self.y)) > 0.01:
            step = min(1.0, SPEED * TICK / d)
            self.x += (x - self.x) * step
            self.y += (y - self.y) * step
            self.path.append((self.x, self.y))
        return "arrived"

    def set_home(self, x: float, y: float) -> str:
        self.home = (x, y)
        return "home set"

    def disarm(self) -> str:
        self.armed = False
        if self.alt > 0:
            self.crashed, self.alt = True, 0.0
        return "motors off"

    def hold(self) -> str:
        return "holding"

    def land(self) -> str:
        if not self.crashed:
            self._climb(0.0)
            self.armed = False
        return "landed"

    def return_home(self) -> str:
        if self.alt > 0:
            self.fly_to(*self.home, self.alt)
        return self.land()

    # the world -------------------------------------------------------------------------------------------
    def _climb(self, alt: float) -> str:
        while abs(alt - self.alt) > 0.01:
            self.alt += max(-CLIMB * TICK, min(CLIMB * TICK, alt - self.alt))
        return "at altitude"

    def closest(self, x: float, y: float) -> float:
        return min(math.hypot(x - a, y - b) for a, b in self.path)


def draw(path, marks, width=46, height=9, size=1000.0) -> str:
    """The path (.) over a square of `size` metres, with one letter per place in `marks`."""
    grid = [[" "] * width for _ in range(height)]

    def put(x, y, char):
        col, row = round(x / size * (width - 1)), round((1 - y / size) * (height - 1))
        if 0 <= col < width and 0 <= row < height:
            grid[row][col] = char
    for x, y in path:
        put(x, y, ".")
    for char, (x, y) in marks.items():
        put(x, y, char)
    return "\n".join("  |" + "".join(row) + "|" for row in grid)
