# “Move the light to my notes.”

The lamp is on, but the light falls on an empty part of the desk. The notebook is still in shadow. A person with both hands busy could ask the lamp to move the light onto the page.

The banner is a **scripted 3D animation**. It illustrates a research goal. The program draws a known scene and follows a timed sequence without running a camera, speech recognizer or vision-language model.

## What happens on screen

| Stage | Animation |
| --- | --- |
| Detect | The renderer draws brackets around the lamp and notebook. |
| Map in 3D | The scan reveals the mesh. The viewpoint swings around the desk to show the distance between the objects. |
| Aim light | The joints pivot. The beam crosses the desk and brightens the notebook one part at a time. |

## What I’d like to test

I’d start with two notebooks in a 3D scene. If I ask for the one beside the pencil in Khmer and again in English, does the system choose the same notebook? I’d then move the camera and try again before testing whether it can aim the light.

## Inside the renderer

- [lamp.py](./lamp.py) defines the geometry, joint angles and camera path.
- [geo.py](./geo.py) projects the vertices and passes them to the renderer.
- [render.cpp](./render.cpp) draws triangles, compares depth at each pixel and produces solid and wireframe layers.
- [stage.py](./stage.py) combines those layers with the skyline, overlays, shadows and lighting. [letters.py](./letters.py) contains the pixel lettering.

## Render locally

On Linux, run these commands from this directory with Python 3, a C++17 compiler and the DejaVu fonts installed. The original title captions use Space Grotesk Bold. The script falls back to DejaVu Sans Bold if that font is unavailable.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy pillow
g++ -O3 -std=c++17 -shared -fPIC render.cpp -o render.so
.venv/bin/python stage.py
```

The output is a 1280 × 448 GIF and a still PNG in this directory. For five sample frames, run the last command with `--test`.
