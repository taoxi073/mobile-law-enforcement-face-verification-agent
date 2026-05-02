# Mobile Law-Enforcement Face Verification Agent

An AI-agent-assisted face verification system for mobile law-enforcement identity checking.

## Project Overview

This project focuses on a mobile law-enforcement identity verification scenario. It uses face recognition as the core technical route and introduces AI Agent assistance for code development, dataset organization, experiment analysis, threshold tuning, and report generation.

The system is designed to support three major verification tasks:

- **Known identity verification**: matching a probe face against the registered gallery database.
- **Unknown identity rejection**: identifying people who are not included in the gallery database.
- **Experiment automation**: generating metrics such as Accuracy, FAR, FRR, rejection rate, and Top-1 matching results.

## Dataset Structure

```text
dataset/
├── gallery/   # Registered identity images
├── probe/     # Test images for known identities
└── unknown/   # Out-of-gallery identities for rejection experiments
```

## Core Workflow

```text
Input Image
   ↓
Face Detection
   ↓
Feature Extraction
   ↓
Cosine Similarity Matching
   ↓
Threshold-based Identity Decision
   ↓
Known / Unknown Result
   ↓
Metric Analysis and Report Generation
```

## Technical Stack

- Python
- PyTorch
- OpenCV
- FaceNet-style face embedding model
- Cosine similarity matching
- Threshold-based rejection
- AI Agent assisted coding and experiment analysis

## Planned Agent Workflow

This project plans to use Xiaomi MiMo API to build a multi-agent development workflow:

1. **Code Development Agent**  
   Generates and fixes Python scripts for face feature extraction, similarity matching, metric calculation, and visualization.

2. **Experiment Analysis Agent**  
   Analyzes threshold changes, FAR/FRR trade-offs, rejection performance, and experimental reliability.

3. **Research Writing Agent**  
   Converts system design, experimental procedures, and result analysis into structured academic writing.

## Current Status

The project is currently under local development and graduation-design experimentation. The repository is used to organize the project structure, technical route, and experimental workflow.

## Future Work

- Expand the unknown identity dataset.
- Improve FAR and rejection-rate experiments.
- Add visualization for similarity score distributions.
- Build automated experiment reports.
- Integrate Xiaomi MiMo API for agent-based development and research writing.
