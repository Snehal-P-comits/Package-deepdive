# Package Deep Dive

A personal learning and experimentation repository focused on understanding the internal architecture, execution flow, and design patterns used in Python packages.

The repository contains:
- isolated proof-of-concept experiments
- package behavior analysis
- internal function tracing
- dependency validation experiments
- runtime inspection utilities
- notes and observations from reverse engineering sessions

---

# Objectives

- Explore how Python packages initialize and execute
- Understand import-time execution flow
- Study internal APIs and package architecture
- Experiment with dependency compatibility systems
- Analyze warnings, exceptions, and runtime safeguards
- Build small reproducible POCs for learning purposes

---

# Current Focus

## Requests

Areas explored include:
- compatibility validation
- dependency checks
- warning systems
- import lifecycle tracing
- runtime version inspection
- internal utility behavior

Official Documentation:
https://requests.readthedocs.io/

---

# Repository Structure

```text
Package-deepdive/
├─ compatible/
│  ├─ common/
│  ├─ POC1_direct_invocation/
│  ├─ POC2_failure_testing/
│  ├─ POC3_real_version_testing/
│  ├─ POC4_import_tracing/
│  └─ POC5_warning_system/
│
├─ notes/
├─ experiments/
└─ README.md
