I’m **Sophat Odom**, a final-year computer science student at the Institute of Technology of Cambodia. My research experience involves object detection and semantic segmentation in street scenes.

I’m interested in how an object’s 3D position and orientation can be estimated from a single image, particularly when only part of the object is visible.

[Portfolio](https://portfolio-gilt-five-13.vercel.app/) · [Email](mailto:sophatodom.88@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sophat-odom-64853b3b3/)

## Research

**[Motorcycle helmet detection in Cambodian traffic](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection)**

During my internship at ITC, I investigated how well a YOLO11s helmet detector trained on Indian traffic images generalized to Cambodian traffic. I fine-tuned it on 160 Cambodian images and evaluated both versions on the same 600 images. Overall mAP50 increased from 41.13% to 58.69%.

| Before fine-tuning | After fine-tuning |
| --- | --- |
| ![Baseline detections at a Cambodian intersection](https://raw.githubusercontent.com/KingChocoLate/Helmet_Motorcycle_Detection/main/docs/helmet-study/baseline.png) | ![Detections at the same intersection after fine-tuning](https://raw.githubusercontent.com/KingChocoLate/Helmet_Motorcycle_Detection/main/docs/helmet-study/tuned.png) |
| 5 of 41 motorcycles detected in this image | 16 of 41 motorcycles detected in this image |

For uncovered heads, precision increased from 34.76% to 49.65%, while recall remained around 35%. The fine-tuned detector still missed about two in three uncovered heads.

[Experiment setup](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/experiments.md) · [Results by class](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/detection.csv)

**[Pedestrian path segmentation](https://github.com/KingChocoLate/KingChocoLate/blob/main/work/paths/README.md)**

I’m responsible for the YOLO semantic segmentation experiments in an LBE/JICA research project at ITC. I fine-tuned YOLO26n and YOLO26s on WalkScapes and compared two input resolutions. I examine how often the models classify risky surfaces, such as roads and bike paths, as walkable.

## Independent projects

I built two leaf classifiers in PyTorch. The [tomato model](https://github.com/KingChocoLate/Deep_Learning/tree/Image_Classification) predicts one of ten classes. The [apple model](https://github.com/KingChocoLate/Deep_Learning/tree/Multilabel_Classification) can predict several diseases on the same leaf.

[Other projects](https://github.com/KingChocoLate/KingChocoLate/blob/main/PROJECTS.md)
