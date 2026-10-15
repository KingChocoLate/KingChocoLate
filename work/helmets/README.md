# Motorcycle helmet detection across India and Cambodia

**Computer vision research internship · Institute of Technology of Cambodia · July–September 2026**

[Repository](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection) · [Fine-tuning script](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/fine_tune_cambodia.py) · [Evaluation script](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/test.py)

Would a helmet detector trained on Indian traffic work on Cambodian streets? I tested the original YOLO11s checkpoint on Cambodian images, then fine-tuned a copy using a small local dataset.

## Local data

<picture>
  <source media="(max-width: 720px)" srcset="./split-mobile.png">
  <img src="./split.png" width="100%" alt="Of 200 Cambodian images, 160 were used for fine-tuning and 40 for validation. Each square represents one image.">
</picture>

The 160 training images updated the model weights. The other 40 were used for validation. A separate test set would be needed to estimate performance on unseen traffic independently of checkpoint selection.

## What I look for in the comparison

The evaluation script compares the original and locally adapted checkpoints on the same split. I’m especially interested in the distinction between two kinds of error for the `NoHelmet` class.

| Question | Metric |
| --- | --- |
| Of the riders without helmets, how many did the detector find? | Recall |
| Of the detections labeled `NoHelmet`, how many were correct? | Precision |

I’d read those values alongside the per-class average precision for `BikeWithRider`, `Helmet` and `NoHelmet`. A single average can hide a change in the class I care about most.
