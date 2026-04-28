# Climate NER Extension Analysis - Honor Path

## 1. The Challenge
The base spaCy model (`en_core_web_sm`) is great at general entities like dates and countries but often misses domain-specific climate terminology. For instance, it sees "1.5°C" as just a number (`CARDINAL`) rather than a critical climate threshold.

## 2. Implemented Custom Entities
I added an `EntityRuler` before the statistical NER to capture 10 specific patterns across 3 categories:
- **AGREEMENT/POLICY:** Paris Agreement, Kyoto Protocol, COP28.
- **CLIMATE_EVENT:** Flash flood, Extreme heatwave, Wildfire.
- **THRESHOLD:** 1.5°C, 2°C, Carbon neutral.

## 3. Comparison (Before vs. After)

| Entity | Base Model Prediction | Custom Rule Prediction | Impact |
| :--- | :--- | :--- | :--- |
| Paris Agreement | ORG / WORK_OF_ART | AGREEMENT | More specific context |
| 1.5 | CARDINAL | THRESHOLD | Captured as a climate target |
| Flash flood | None (Ignored) | CLIMATE_EVENT | New domain awareness |

## 4. Engineering Trade-offs
By placing the `EntityRuler` **before** the `ner` component, I ensured that my high-precision rules take priority. This prevents the statistical model from misclassifying "Paris Agreement" as just a generic organization. However, the trade-off is that these rules are "rigid"—they only catch exactly what we define.

## 5. Sample Output
The pipeline now successfully extracts:
- `Paris Agreement` -> AGREEMENT
- `flash flood` -> CLIMATE_EVENT
- `1.5` -> THRESHOLD