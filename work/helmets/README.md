# Motorcycle helmet detection in Cambodian traffic

[Full study and code](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection) · [Experiment setup](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/experiments.md) · [Results by class](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/docs/helmet-study/detection.csv)

During my internship at the Institute of Technology of Cambodia, I investigated how well a motorcycle helmet detector generalized across Indian and Cambodian traffic images and whether fine-tuning with limited Cambodian training data could improve its performance.

I used 160 Cambodian images for fine-tuning, 40 for validation and 600 separate images for evaluation. Some camera locations appeared in more than one split. I had seen the baseline results before planning the fine-tuning runs, so I would use new intersections for an independent follow-up.

The full study above contains the model comparisons, example frames and limitations.
