from manim import *
import numpy as np
from scipy.integrate import solve_ivp

def three_body_deriv(t, state, masses):
    x1, y1, z1, x2, y2, z2, x3, y3, z3, vx1, vy1, vz1, vx2, vy2, vz2, vx3, vy3, vz3 = state
    m1, m2, m3 = masses
    r1 = np.array([x1, y1, z1])
    r2 = np.array([x2, y2, z2])
    r3 = np.array([x3, y3, z3])
    F12 = m2 * (r2 - r1) / np.linalg.norm(r2 - r1) ** 3
    F13 = m3 * (r3 - r1) / np.linalg.norm(r3 - r1) ** 3
    F21 = m1 * (r1 - r2) / np.linalg.norm(r1 - r2) ** 3
    F23 = m3 * (r3 - r2) / np.linalg.norm(r3 - r2) ** 3
    F31 = m1 * (r1 - r3) / np.linalg.norm(r1 - r3) ** 3
    F32 = m2 * (r2 - r3) / np.linalg.norm(r2 - r3) ** 3
    a1 = F12 + F13
    a2 = F21 + F23
    a3 = F31 + F32

    return [
        vx1, vy1, vz1,
        vx2, vy2, vz2,
        vx3, vy3, vz3,
        a1[0], a1[1], a1[2],
        a2[0], a2[1], a2[2],
        a3[0], a3[1], a3[2],
    ]

masses = [1, 1, 1]
state0 = [
    -1, 0, 0,
     1, 0, 0,
     0, 1, 0,
     0, 0.5, 0,
     0, -0.5, 0,
     0, 0, 0.5
]
t_span = (0, 10)
n_frames = 600
t_eval = np.linspace(*t_span, n_frames)

sol = solve_ivp(lambda t, y: three_body_deriv(t, y, masses), t_span, state0, t_eval=t_eval, rtol=1e-9)
b1 = sol.y[0:3].T
b2 = sol.y[3:6].T
b3 = sol.y[6:9].T

# Custom colors (Manim color objects from hex)
LIGHTGREEN = "#90ee90"   # light green
SALMON = "#fa8072"       # salmon
SKYBLUE = "#87ceeb"      # sky blue

class ThreeBodySimulation3D(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        self.add(axes)

        frame_tracker = ValueTracker(0)
        colors = [LIGHTGREEN, SALMON, SKYBLUE]
        positions = [b1, b2, b3]

        spheres = []
        traces = []
        for i in range(3):
            sphere = Sphere(center=positions[i][0], radius=0.15, color=colors[i])
            trace = VMobject(color=colors[i], stroke_width=2)
            trace.set_points_as_corners([positions[i][0]])
            spheres.append(sphere)
            traces.append(trace)
            self.add(sphere, trace)

        self.move_camera(phi=75 * DEGREES, theta=30 * DEGREES)

        for idx, sphere in enumerate(spheres):
            sphere.add_updater(lambda m, dt, idx=idx: m.move_to(positions[idx][int(frame_tracker.get_value())]))
        for idx, trace in enumerate(traces):
            def update_trace(m, dt, idx=idx):
                frame = int(frame_tracker.get_value())
                if frame < n_frames:
                    m.set_points_as_corners([*positions[idx][:frame + 1]])
            trace.add_updater(update_trace)

        # Animate for 20 seconds
        self.play(
            frame_tracker.animate.set_value(n_frames - 1),
            run_time=20,  # 20 seconds duration
            rate_func=linear
        )

        for s in spheres:
            s.clear_updaters()
        for t in traces:
            t.clear_updaters()
        self.wait(1)

        
#How to run after downloading from github:
#1. Install Manim Community Edition (CE) if you haven't already. You can find the installation instructions on the official Manim website: https://docs.manim.community/en/stable/installation.html
#2. Open a terminal or command prompt.
#3. Navigate to the directory where you saved the MTBP.py file using the cd command. For example:   cd path/to/your/directory
#4. Run the following command to render the animation:
#   manim -pqh MTBP.py ThreeBodySimulation3D

