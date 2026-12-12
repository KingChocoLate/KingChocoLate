<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/workbench.png">
  <img src="./assets/workbench.gif" width="100%" alt="Sophat Odom · Computer vision. In this concept animation, a desk lamp shines beside a dark notebook. A voice request moves the light onto the open pages.">
</picture>

<p align="center">
  <a href="#current-focus"><img src="./assets/research.png" alt="Research" width="134"></a>
  <a href="./PROJECTS.md"><img src="./assets/projects.png" alt="Projects" width="134"></a>
  <a href="mailto:sophatodom.88@gmail.com"><img src="./assets/email.png" alt="Email" width="134"></a>
  <a href="https://www.linkedin.com/in/sophat-odom-64853b3b3/"><img src="./assets/linkedin.png" alt="LinkedIn" width="134"></a>
</p>

I’m **Sophat Odom**, a final-year computer science student at the **Institute of Technology of Cambodia**.

My current interests are object detection and image segmentation. I’m also learning 3D reconstruction to understand how machines can recover spatial information from images.

I’m looking for a **computer vision research internship**.

## My research path

<picture>
  <source media="(max-width: 720px)" srcset="./assets/roadmap-mobile.png">
  <img src="./assets/roadmap.png" width="100%" alt="Current work · Computer vision for helmet detection and pedestrian path segmentation. Learning now · 3D reconstruction from photos taken at different angles. Long-term goal · Use vision-language models to ground Khmer and English commands in 3D space.">
</picture>

## Current focus

<picture>
  <source media="(max-width: 720px)" srcset="./assets/focus-mobile.png">
  <img src="./assets/focus.png" width="100%" alt="Two street illustrations. For LBE/JICA, I’m comparing YOLO with the team’s approach to pedestrian path segmentation. In parallel, I’m studying feature matching, camera pose estimation and triangulation for 3D reconstruction.">
</picture>

<details>
<summary>A two-view experiment I want to try</summary>

I’d photograph the same street corner from two positions with a calibrated camera. Can I recover the shape of the curb from those two photos?

1. Match SIFT features between the images.
2. Use RANSAC to estimate the essential matrix and reject inconsistent matches.
3. Recover the relative camera pose and triangulate the matched points.
4. Project the 3D points back onto both images and measure how far they land from the original features.

I’d start with the shape of the curb. To report distances in metres, I’d also need a scale reference, such as the measured distance between the two camera positions.

</details>

## Selected work

<a href="./work/paths/README.md">
  <picture>
    <source media="(max-width: 720px)" srcset="./assets/paths-mobile.png">
    <img src="./assets/paths.png" width="100%" alt="Pedestrian path segmentation · LBE/JICA · In progress. I’m testing YOLO to map sidewalks and zebra crossings.">
  </picture>
</a>

<a href="./work/helmets/README.md">
  <picture>
    <source media="(max-width: 720px)" srcset="./assets/helmets-mobile.png">
    <img src="./assets/helmets.png" width="100%" alt="Motorcycle helmet detection · ITC research internship. I adapted a detector trained in India to Cambodian traffic.">
  </picture>
</a>

<a href="https://github.com/NearMe-Social">
  <picture>
    <source media="(max-width: 720px)" srcset="./assets/nearme-mobile.png">
    <img src="./assets/nearme.png" width="100%" alt="NearMe Social · Project lead. I led a team of seven and worked on the backend for a location-based social app.">
  </picture>
</a>

[Segmentation study](./work/paths/README.md) · [Helmet detection code](https://github.com/KingChocoLate/Helmet_Motorcycle_Detection) · [NearMe Social on GitHub](https://github.com/NearMe-Social) · [My role](./work/nearme/README.md)

## Tools I use

<picture>
  <source media="(max-width: 720px)" srcset="./assets/stack-mobile.png">
  <img src="./assets/stack.png" width="100%" alt="Computer vision · Python for data preparation, PyTorch for training loops, YOLO for detection and segmentation. Web applications · Vue 3 for interfaces, NestJS for REST APIs and PostgreSQL for application data. Development · Git for version control, Linux for local development and Docker for containers.">
</picture>
