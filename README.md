# Climate Terminology NER Extension 🌍

This project is part of the **AI.SPIRE Honor Path** (Module 6). It focuses on enhancing a standard Named Entity Recognition (NER) pipeline to better identify domain-specific climate change terminology using spaCy's `EntityRuler`.

## 📌 Project Overview
General-purpose NLP models often struggle with niche scientific or policy-driven language. This extension introduces a rule-based layer that sits before the statistical NER model to ensure critical climate entities—like international agreements and specific global warming thresholds—are captured with high precision.

## 🛠️ Tech Stack
- **Language:** Python 3
- **Library:** spaCy (v3.x)
- **Environment:** WSL (Ubuntu) / VS Code
- **Version Control:** Git & GitHub

## 🚀 Key Features
- **Custom EntityRuler:** A pipeline component that prioritizes user-defined patterns.
- **Climate-Specific Categories:**
  - `AGREEMENT`: Captures treaties like the Paris Agreement and Kyoto Protocol.
  - `POLICY`: Identifies global summits (e.g., COP28).
  - `THRESHOLD`: Recognizes critical targets like 1.5°C using Regex patterns.
  - `CLIMATE_EVENT`: Flags specific weather-related disasters.

## 📂 Project Structure
- `stretch_custom_ner.py`: The core script implementing the spaCy pipeline.
- `stretch_analysis.md`: A detailed report comparing the model's performance before and after the rule implementation.

## ✍️ Author
**Hashem Al-Qurashi** Lead Developer & Computer Science Student @ AI.SPIRE Honor Path