- **Blip:** [Amazon S3 Vectors](https://www.thoughtworks.com/radar/platforms/amazon-s3-vectors)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what embeddings and vector search are, and have an AWS account.

---

## Current state (late 2026)

Vector databases keep their indexes in memory or on fast disks, which gets expensive at billions of vectors, even when most queries can wait a fraction of a second. Amazon S3 Vectors moves vector storage into S3 itself: "vector buckets" hold indexes you can query by similarity, with metadata filters and IAM permissions, integrated with Bedrock Knowledge Bases and OpenSearch. The November 2025 Radar put it in Assess while it was in preview, for large-volume applications where low latency isn't the main concern. It reached general availability in December 2025, with much higher limits, up to two billion vectors per index. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain where S3 Vectors fits next to a vector database.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/amazon-s3-vectors) (~1 min) — native vector storage and search in S3, and the trade-off between cost and latency.
- [ ] **~15 min** · Read: [Amazon S3 Vectors Reaches GA](https://www.infoq.com/news/2026/01/aws-s3-vectors-ga/) (Steef-Jan Wiggers, InfoQ, Jan 2026, ~4 min) — what changed at general availability, the "storage-first" approach to retrieval, and how practitioners compare it to dedicated vector databases.

## Level 2 — Store and query vectors (~35 min)

Create a vector index, fill it, and query it.

- [ ] **~35 min** · **Do:** Follow [Getting started with S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-getting-started.html) (AWS docs) to create a vector bucket and an index, insert some embeddings with metadata, and run a similarity query with a metadata filter. Check the [limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html) against an application you know. Done when you can say whether its latency and limits would fit that application, and delete the bucket afterwards.

## Wrap-up

This plan covers it for a generalist. If you need low-latency search on a smaller dataset, a vector extension to a database you already run, like [[pgvector]], is usually simpler.

## Review the blip

- [ ] **~5 min** · Re-read [Amazon S3 Vectors](https://www.thoughtworks.com/radar/platforms/amazon-s3-vectors) now that you know the topic.

## Related blips

- **[[turbopuffer]]**: another vector search engine built on object storage, for cheap search at large scale.
- **[[pgvector]]**: vector search inside PostgreSQL, the usual choice when the data is already in a relational database.
