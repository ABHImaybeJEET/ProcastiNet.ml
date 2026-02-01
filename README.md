# ProcrastiNet

Modeling when humans actually start working under deadlines using ML/DL.

---

## Project Overview

ProcrastiNet treats procrastination as a **time-to-event problem**, modeling the moment a person initiates work rather than task completion or performance.

The project is built incrementally to ensure modeling rigor and clear reasoning at each stage.

---

## Day 0 – Project Setup & Framing

- Defined procrastination as a **behavioral timing problem**
- Chose survival analysis over regression or classification
- Set up reproducible project structure and environment
- Locked problem scope and evaluation philosophy

---

## Day 1 – Synthetic Behavioral Data

- Designed a synthetic data generator to simulate deadline-driven behavior
- Modeled user styles (early, normal, last-minute)
- Incorporated task difficulty, urgency dynamics, and randomness
- Generated a dataset suitable for both classical ML and DL models

---

## Day 2 – Survival Analysis (Core ML)

- Modeled task initiation using a **Cox Proportional Hazards model**
- Treated “starting work” as the event of interest
- Analyzed feature impact using hazard coefficients
- Visualized procrastination patterns via survival curves

---

## Current Status

- ✅ Data generation
- ✅ Survival model + survival curves
- ⏳ LSTM-based hazard modeling
- ⏳ GenAI explanation layer
- ⏳ End-to-end deployment

---

## Key Insight

Human procrastination is noisy but **statistically structured**.  
ProcrastiNet focuses on modeling this structure rather than forcing deterministic predictions.
