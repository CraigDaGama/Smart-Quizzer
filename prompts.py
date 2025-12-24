CONCEPT_PROMPT = """
Extract the key concepts from the text below.

Rules:
- Return ONLY a JSON array
- No markdown
- No explanation
- Example: ["Concept 1", "Concept 2"]

TEXT:
{text}
"""

QUIZ_PROMPT = """
Generate {n} multiple-choice questions from the text below.

Rules:
- Difficulty: {difficulty}
- Include explanations: {explanations}
- Return ONLY valid JSON
- No markdown
- No extra text

JSON format:
[
  {{
    "question": "string",
    "answer": "string",
    "distractors": ["string", "string", "string"],
    "difficulty": "easy | medium | hard",
    "explanation": "string"
  }}
]

TEXT:
{text}
"""
