import spacy
from spacy.language import Language

# 1. تحميل النموذج
nlp = spacy.load("en_core_web_sm")

# 2. إضافة الـ EntityRuler
ruler = nlp.add_pipe("entity_ruler", before="ner")

# 3. تعريف 10 أنماط تغطي 3 أنواع على الأقل
patterns = [
    # النوع الأول: AGREEMENT / POLICY
    {"label": "AGREEMENT", "pattern": "Paris Agreement"},
    {"label": "AGREEMENT", "pattern": "Kyoto Protocol"},
    {"label": "POLICY", "pattern": [{"LOWER": "cop"}, {"IS_DIGIT": True}]},
    {"label": "POLICY", "pattern": "Net Zero Act"},
    
    # النوع الثاني: CLIMATE_EVENT
    {"label": "CLIMATE_EVENT", "pattern": "flash flood"},
    {"label": "CLIMATE_EVENT", "pattern": "extreme heatwave"},
    {"label": "CLIMATE_EVENT", "pattern": "wildfire"},
    
    # النوع الثالث: THRESHOLD (تحسين النمط ليمسك الدرجات والأرقام المناخية)
    {"label": "THRESHOLD", "pattern": [{"TEXT": {"REGEX": r"^1\.5°?C?$"}}]}, # يمسك 1.5 أو 1.5°C
    {"label": "THRESHOLD", "pattern": [{"TEXT": {"REGEX": r"^2°?C?$"}}]},   # يمسك 2°C
    {"label": "THRESHOLD", "pattern": "carbon neutral"}
]

ruler.add_patterns(patterns)

# 4. نص اختبار شامل
text = """The Paris Agreement was signed to prevent a flash flood crisis. 
At COP28, experts warned that hitting 1.5°C is a dangerous threshold, 
similar to the Kyoto Protocol targets for being carbon neutral."""

doc = nlp(text)

# 5. الطباعة
print(f"{'Entity':<20} | {'Label':<15}")
print("-" * 40)
for ent in doc.ents:
    print(f"{ent.text:<20} | {ent.label_:<15}")