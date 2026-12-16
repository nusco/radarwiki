- **Blip:** [Large vision model (LVM) platforms](https://www.thoughtworks.com/radar/platforms/large-vision-model-lvm-platforms)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know, roughly, what computer vision models do, for example from [[YOLO]].

---

## Current state (late 2026)

Large vision models are foundation models for images and video: they segment, detect, track and describe what they see, often from a text prompt, without training for each task. Meta's Segment Anything models are the best-known example, and SAM 3 (November 2025) can find and track all instances of a concept, like "yellow school bus", in images and video. Using them in production is still harder than calling an LLM: video data must be collected, labeled, versioned and monitored. That's what the platforms in the blip address. Roboflow and V7 manage datasets, annotation (increasingly done by the models themselves), training and deployment, while NVIDIA's DeepStream builds real-time video pipelines on its GPUs. Meanwhile, multimodal LLMs that understand images have taken over many simpler vision tasks.

## Level 1 — What they are (~20 min)

Know what large vision models can do today.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/large-vision-model-lvm-platforms) (~2 min) — the engineering challenges of video data, and the platforms that address them.
- [ ] **~15 min** · Read: [New Segment Anything Models Make it Easier to Detect Objects and Create 3D Reconstructions](https://about.fb.com/news/2025/11/new-sam-models-detect-objects-create-3d-reconstructions/) (Meta, Nov 2025, ~5 min) — what SAM 3 does with text and visual prompts, and where it falls short.

## Level 2 — Try a model and a platform (~35 min)

See what a vision model can do on your images, and what a platform adds.

- [ ] **~15 min** · **Do:** Open the [Segment Anything Playground](https://aidemos.meta.com/segment-anything/) (Meta) and upload a few images or a short video of your own. Segment objects with a click and with a text prompt, and track one through the video. Note where it fails.
- [ ] **~20 min** · Skim: [Roboflow Documentation](https://docs.roboflow.com/) (Roboflow docs) — the workflow from uploading images to labeling, training and deploying a model. Done when you can say which steps of a real vision project the model alone doesn't cover.

## Wrap-up

This plan covers it for a generalist. Real-time video at scale, the domain of DeepStream, is a specialty of its own.

## Review the blip

- [ ] **~5 min** · Re-read [Large vision model (LVM) platforms](https://www.thoughtworks.com/radar/platforms/large-vision-model-lvm-platforms) now that you know the topic.

## Related blips

- **[[YOLO]]**: a family of fast, specialized vision models, often deployed with these platforms.
