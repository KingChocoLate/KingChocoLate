I’m **Sophat Odom**, a final-year computer science student at the Institute of Technology of Cambodia. I work on object detection and image segmentation in street scenes.

I’m learning camera geometry. One question I want to study is how to estimate an object’s 3D position and orientation from a single image when part of it is hidden.

[Portfolio](https://portfolio-gilt-five-13.vercel.app/) · [Email](mailto:sophatodom.88@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sophat-odom-64853b3b3/)

## Research

**[Motorcycle helmet detection in Cambodian traffic](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection)**

During my internship at ITC, I tested a YOLO11s detector trained on Indian traffic images. After fine-tuning on 160 Cambodian images, mAP50 rose from 41.13% to 58.69% on the same 600 evaluation images.

| Before fine-tuning | After fine-tuning |
| --- | --- |
| ![Baseline detections at a Cambodian intersection](https://raw.githubusercontent.com/KingChocoLate/Helmet_Motorcycle_Detection/main/docs/helmet-study/baseline.png) | ![Detections at the same intersection after fine-tuning](https://raw.githubusercontent.com/KingChocoLate/Helmet_Motorcycle_Detection/main/docs/helmet-study/tuned.png) |
| 5 of 41 motorcycles detected | 16 of 41 motorcycles detected |

For uncovered heads, precision increased from 34.76% to 49.65% after fine-tuning, while recall decreased slightly from 35.10% to 34.34%.

[Experiment setup](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/experiments.md) · [Results by class](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/detection.csv)

**[Pedestrian path segmentation](https://github.com/KingChocoLate/KingChocoLate/blob/main/work/paths/README.md)**

I’m responsible for the YOLO experiments in an LBE/JICA project at ITC. I compare model sizes and input resolutions, paying particular attention to where the model labels risky ground as walkable.

## Independent projects

I built two leaf classifiers in PyTorch. The [tomato model](https://github.com/KingChocoLate/Deep_Learning/tree/Image_Classification) predicts one of ten classes. The [apple model](https://github.com/KingChocoLate/Deep_Learning/tree/Multilabel_Classification) can predict several diseases on the same leaf.

[Other projects](https://github.com/KingChocoLate/KingChocoLate/blob/main/PROJECTS.md)
