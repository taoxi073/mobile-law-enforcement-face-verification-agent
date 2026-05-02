# Experiment Plan

## 1. Dataset Preparation

- gallery: registered personnel images
- probe: known-identity test images
- unknown: out-of-gallery personnel images

## 2. Feature Extraction

Use a FaceNet-style model to extract face embeddings.

## 3. Similarity Matching

Calculate cosine similarity between probe embeddings and gallery embeddings.

## 4. Threshold Decision

If the highest similarity score is greater than or equal to the threshold, the person is treated as a known identity. Otherwise, the person is rejected as unknown.

## 5. Metrics

- Accuracy
- FAR
- FRR
- Unknown rejection rate
- Top-1 matching accuracy
