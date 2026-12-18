# Three-Body-Problem

A Manim 3D animation that numerically solves and displays the equal-mass three-body problem.

## Requirements

- Python 3
- Manim Community Edition
- NumPy
- SciPy

Install the Python dependencies:

```bash
python -m pip install manim numpy scipy
```

## Run

From the project directory:

```bash
manim -pqh TBP_A.py ThreeBodySimulation3D
```

The `-p` option plays the finished animation, `-qh` uses a low-quality render, and `-qk` uses a 4K render.
