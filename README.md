# Context Sentinel

[![Tests](https://github.com/GabrielMorales-IA/context-sentinel/actions/workflows/tests.yml/badge.svg)](https://github.com/GabrielMorales-IA/context-sentinel/actions/workflows/tests.yml)

![License](https://img.shields.io/badge/license-MIT-blue)

**An open-source framework for conversational integrity in large language models.**

Developed by Gabriel Morales.

## Project Status

Early development — Research and prototyping.

## Overview

Context Sentinel is an open-source research and engineering project designed to detect, measure, and mitigate conversational degradation in large language models (LLMs).

The project investigates how extended conversations affect the reliability, consistency, and accuracy of AI-generated responses.

## The Problem

During extended conversations, language models may experience:

- Context degradation.
- Instruction loss.
- Logical contradictions.
- Hallucination propagation.
- Objective drift.
- Inconsistent information retention.

These issues can reduce the reliability of AI-assisted workflows.

## Research Hypothesis

An independent evaluation system that tracks conversational facts, constraints, instructions, and decisions may help identify conversational degradation and support context recovery.

This hypothesis will be evaluated through controlled experiments and reproducible benchmarks.

## Project Objectives

- Detect contradictions within conversations.
- Identify forgotten instructions and constraints.
- Track conversational consistency over time.
- Provide evidence-based diagnostic reports.
- Develop context recovery mechanisms.
- Evaluate detection accuracy using reproducible benchmarks.

## Proposed Architecture

1. Conversation ingestion.
2. Information extraction.
3. Context state tracking.
4. Integrity evaluation.
5. Diagnostic reporting.
6. Context recovery.

## Roadmap

- [ ] Research and methodology.
- [ ] Rule-based contradiction detection.
- [ ] Conversational state tracking.
- [ ] Benchmark dataset development.
- [ ] Conversational integrity evaluation.
- [ ] Context recovery engine.
- [ ] Graphical user interface.
- [ ] Cross-platform integration.

## Technology Stack

- Python
- Git
- GitHub

Additional technologies will be introduced as the project evolves.

## Research References

- [LLMs Get Lost In Multi-Turn Conversation](https://github.com/microsoft/lost_in_conversation)
- [Context Rot — Chroma Research](https://www.trychroma.com/research/context-rot)

## Limitations

Context Sentinel is an experimental project. It does not currently guarantee factual accuracy, detect every hallucination, or provide a validated measure of conversational integrity.

## Development Transparency

This project is developed with AI-assisted research, programming, and documentation. Design decisions, implementations, and experimental results will be documented throughout development.

## Author

Gabriel Morales

GitHub: [GabrielMorales-IA](https://github.com/GabrielMorales-IA)

## License

This project is licensed under the MIT License.