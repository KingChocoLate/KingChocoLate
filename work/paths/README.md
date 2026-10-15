# Pedestrian path segmentation

**LBE/JICA · Institute of Technology of Cambodia · In progress**

A sidewalk is easy to name in isolation. At a crossing, the distinction gets more interesting. A model has to pick out the part of the road designated for pedestrians without treating the whole road as a footpath.

## My part

My professor invited me to test YOLO segmentation alongside the approach a master’s student is working on. My task is to compare predictions and help the team decide which model to use.

## Proposed labels

<picture>
  <source media="(max-width: 720px)" srcset="./walk-mobile.png">
  <img src="./walk.png" width="100%" alt="Illustration of a street and the proposed segmentation mask. The sidewalk and crossing are grouped together.">
</picture>

This sketch illustrates the proposed grouping. The colors describe surface categories only. They do not indicate when it is safe to cross.

| Class | Source labels |
| --- | --- |
| Walkable | Sidewalk, zebra crossing |
| Risky | Road, bike path, ground |
| Non-walkable | All remaining labels |

## How I’d compare the models

I’d use the same frames and label mapping for both models. For each class, I’d measure how much the predicted mask overlaps the reference mask using intersection over union. I’d also inspect three kinds of disagreements.

- **Crossings** — Does the mask connect the two sidewalks or pick out only the painted stripes?
- **Curbs** — How far does the sidewalk mask extend into the road?
- **Obstacles** — When a vehicle covers part of a path, does the prediction spill onto it?

The comparison is still in progress.
