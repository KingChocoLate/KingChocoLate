<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/temple.png">
  <img src="./assets/temple.gif" width="100%" alt="Sophat Odom · Computer vision · Phnom Penh, Cambodia. An Angkor-inspired temple drawn with 3D points.">
</picture>

[Research](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection) · [Projects](./PROJECTS.md) · [Email](mailto:sophatodom.88@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sophat-odom-64853b3b3/)

I’m Odom, a final-year computer science student at the **Institute of Technology of Cambodia**. I work on computer vision for the streets around me, from detecting motorcycle helmets to identifying where pedestrians can walk.

## Computer vision

**Can a helmet detector trained in India handle Cambodian traffic?**

During my internship at ITC, I tested whether a small amount of local data could help. The YOLO11s experiment uses **160 Cambodian images for fine-tuning and 40 for validation**. The evaluation script compares both checkpoints on the same split, class by class.

[Study code](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection) · [Fine-tuning](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/fine_tune_cambodia.py) · [Evaluation](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection/blob/main/test.py)

**Where can a pedestrian walk?**

I’m contributing to the LBE/JICA project at ITC. My task is to test whether YOLO can separate walkable paths from roads and other surfaces, then compare it with the team’s current approach.

## Other projects

- **[Finite Automata Workbench](https://github.com/KingChocoLate/Automata)** — Build a state machine, test a string, or convert an NFA to a DFA.
- **[APSARALLAX](https://github.com/KingChocoLate/NASA_APSARALLAX_Demonstration)** — NASA Space Apps project. [Slides](https://github.com/KingChocoLate/NASA_APSARALLAX_Demonstration/blob/main/APSARALLAX_SLIDE.pdf) · [Video](https://github.com/KingChocoLate/NASA_APSARALLAX_Demonstration/blob/main/APSARALLAX_video.mp4)
- **[Typing Master](https://github.com/KingChocoLate/i3_typing_master)** — A browser typing test built with HTML, CSS and JavaScript.

---

The temple above is a 3D sketch inspired by Angkor. A virtual camera moves around a set of points to draw each frame. [Explore the Python code](./assets/temple.py)
