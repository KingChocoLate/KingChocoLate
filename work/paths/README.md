# Pedestrian path segmentation

LBE/JICA research project · Institute of Technology of Cambodia · October 2026–present

At a zebra crossing, does the model pick out the whole crossing or only the painted stripes?

## My work

I run the YOLO segmentation experiments. I fine-tuned YOLO26n and YOLO26s on WalkScapes and compared them at input sizes of 640 and 1024 pixels. I used the same validation images and class mapping for all four configurations.

## How I group the labels

![Illustration of a street and its grouped surface labels](walk.png)

This is a sketch of the label mapping. The classes describe surfaces and cannot tell a pedestrian when it is safe to cross.

| Class | Original labels |
| --- | --- |
| Walkable | Sidewalk, zebra crossing |
| Risky | Road, bike path, ground |
| Non-walkable | All remaining labels |

## What I check

I measure intersection over union (IoU) for each class. I also count how often pixels labeled risky in the reference mask are predicted as walkable. An improvement in mean IoU can hide more errors of this kind.

For a comparison with the team's other model, I plan to use the same frames and inspect disagreements around crossings, curbs and obstacles.

[Back to my profile](https://github.com/KingChocoLate)
