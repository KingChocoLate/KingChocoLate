# Pedestrian path segmentation

LBE/JICA research project · Institute of Technology of Cambodia · October 2026–present

How often does a segmentation model classify risky surfaces as walkable, even when its overall segmentation performance improves?

## My work

I’m responsible for the YOLO semantic segmentation experiments. I fine-tuned YOLO26n and YOLO26s on the WalkScapes dataset and compared four configurations using the same validation images and class mapping.

| Model | Input size |
| --- | --- |
| YOLO26n | 640 px |
| YOLO26n | 1024 px |
| YOLO26s | 640 px |
| YOLO26s | 1024 px |  

## How I group the labels

![Illustration of a street and its grouped surface labels](walk.png)

This is a sketch of the label mapping. The classes describe surfaces and cannot tell a pedestrian when it is safe to cross.

| Class | Original labels |
| --- | --- |
| Walkable | Sidewalk, zebra crossing |
| Risky | Road, bike path, ground |
| Non-walkable | All remaining labels |

## Evaluation

I evaluate each surface class using intersection over union (IoU), the Dice coefficient, precision and recall.

I also measure the percentage of risky pixels incorrectly classified as walkable. This helps me examine whether improvements in overall segmentation performance also reduce errors that matter to pedestrians.

## Next steps

I plan to evaluate the models on our team’s dataset and compare their predictions with those of the team's existing model. I will also investigate how changes to the model affect segmentation performance and inference speed on edge devices.

[Back to my profile](https://github.com/KingChocoLate)
