- **Blip:** [GPGPU](https://www.thoughtworks.com/radar/platforms/gpgpu)
- **Time:** ~2 hours
- **Radar edition:** August 2010 to March 2012 (four editions)
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

In 2010, GPGPU was a niche for scientists. Today, it's the hardware that AI runs on, so this plan gives it real time. It assumes that you can read a little C or C++.

---

## Current state (late 2026)

A graphics card runs thousands of simple cores in parallel, to color millions of pixels at once. General-purpose computing on GPUs (GPGPU) uses that power for other problems that apply the same operation to lots of data. Nvidia launched CUDA in 2006, to program its GPUs in a C-like language, and the open OpenCL standard followed in 2009. In 2012, AlexNet, a neural network trained on two Nvidia gaming cards, won an image recognition contest by a wide margin and started the deep learning boom. Since then, GPUs have become the engine of AI, and Nvidia, whose CUDA ecosystem is still hard to replace, became one of the most valuable companies in the world. AMD, Google's TPUs and other AI chips compete with it, and OpenCL faded. Nobody says "GPGPU" anymore: GPUs are simply the computers that train and run AI models.

## Level 1 — From graphics to everything (~25 min)

How graphics cards turned into general-purpose computers.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/gpgpu) (~1 min) — note the kind of problems it says GPUs are good at, and the cost it warns about.
- [ ] **~20 min** · Read: [8800 GTX laid AI computing foundation](https://www.jonpeddie.com/news/8800-gtx-laid-ai-computing-foundation/) (Jon Peddie Research, Nov 2026, ~6 min) — the first CUDA-capable GPU, what made it different from earlier graphics chips, and the line from it to today's AI accelerators.

## Level 2 — Programming a GPU (~40 min)

What it takes to run your own code on thousands of cores.

- [ ] **~40 min** · Read: [An Even Easier Introduction to CUDA](https://developer.nvidia.com/blog/even-easier-introduction-cuda/) (Mark Harris, NVIDIA, updated May 2025, ~12 min) — a simple loop turned into a CUDA kernel, step by step, with the speedup at each step. You don't need an Nvidia GPU to follow it: read it for the model of threads and blocks. If you have one, run the examples.

## Level 3 — Why AI runs on GPUs (~45 min)

What limits the speed of a model on a GPU.

- [ ] **~45 min** · Read: [Making Deep Learning Go Brrrr From First Principles](https://horace.io/brrr_intro.html) (Horace He, Mar 2022, ~14 min) — a PyTorch engineer explains the three things a model can spend its time on: compute, memory bandwidth and overhead. It explains why GPUs are often waiting for data, not computing.

## Wrap-up

This plan covers GPUs for a generalist. Running models on your own hardware is in [[Ollama]] and [[vLLM]].

## Review the blip

- [ ] **~5 min** · Re-read [GPGPU](https://www.thoughtworks.com/radar/platforms/gpgpu) now that you know the topic.

## Related blips

- **[[Concurrency abstractions and patterns]]**: a technique from the same editions, about making use of many cores.
- **[[PyTorch]]**: the most common framework for training models on GPUs.
- **[[vLLM]]**: an engine for serving large language models efficiently on GPUs.
