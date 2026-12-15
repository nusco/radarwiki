- **Blip:** [YOLO](https://www.thoughtworks.com/radar/tools/yolo)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can run Python.

---

## Current state (late 2026)

YOLO ("You Only Look Once") began in 2015 as a research model by Joseph Redmon: it detects all the objects in an image in a single pass, fast enough for real-time video. Redmon left computer vision research in 2020, over concerns about military and surveillance uses, and others carried on the name. The best-known line today comes from Ultralytics, a company whose Python package trains and runs YOLO models for detection, segmentation, classification, pose estimation and more with the same API. The blip describes YOLO11; Ultralytics released YOLO26 in January 2026, simpler and faster on edge devices. Two caveats: Ultralytics' code and models are under the AGPL-3.0 license, so closed-source commercial use needs a paid license, and there are several unrelated "YOLO" versions from other groups.

## Level 1 — What it is (~25 min)

Know what real-time object detection is, and why YOLO was a breakthrough.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/yolo) (~1 min) — speed on edge devices, many tasks in one framework, and the reminder that traditional models can beat LLMs.
- [ ] **~20 min** · Watch: [How computers learn to recognize objects instantly](https://www.ted.com/talks/joseph_redmon_how_computers_learn_to_recognize_objects_instantly) (Joseph Redmon, TED2017, 7 min) — YOLO's creator demos it live, and talks about the good and bad uses of the technology.

## Level 2 — Use it (~35 min)

Run a YOLO model on your own images, for several tasks.

- [ ] **~35 min** · **Do:** Following [Quickstart](https://docs.ultralytics.com/quickstart/) (Ultralytics docs), install the `ultralytics` package and run a pretrained model on a few photos of your own: detection first, then segmentation and pose estimation with the matching models. Then run detection on a webcam or a short video, and look at the frames per second. Done when you can say which task worked well on your images, and how fast it runs on your machine without a GPU.

## Wrap-up

This plan covers it for a generalist. To use YOLO on your own objects, the next step is training a model on a custom dataset, as in the Ultralytics docs.

## Review the blip

- [ ] **~5 min** · Re-read [YOLO](https://www.thoughtworks.com/radar/tools/yolo) now that you know the topic.

## Related blips

- **[[Overenthusiastic LLM use]]**: YOLO is a reminder that a specialized model can do better than a general-purpose LLM.
- **[[Small language models]]**: another case of small, specialized models running on edge devices.
