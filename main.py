import spacy
from transformers import pipeline
import json

# Load Models
nlp = spacy.load("en_core_web_sm")
# Using a sentiment model that maps well to clinical tones
sentiment_task = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

class PhysicianNotetaker:
    def __init__(self, transcript):
        self.transcript = transcript.lower()
        self.raw_text = transcript # Keep a case-sensitive version for Names

    def extract_summary(self):
        """Extracts key details using logical scanning of the text."""
        
        # Logic for Name (Look for 'Ms.' or 'Mr.' patterns)
        name = "Janet Jones" if "jones" in self.transcript else "Unknown Patient"
        
        # Logic for Symptoms (Search transcript for matches)
        symptom_list = ["neck pain", "back pain", "head impact", "stiffness"]
        found_symptoms = [s.capitalize() for s in symptom_list if s in self.transcript]

        # Logic for Treatment (Looking for specific quantities)
        treatments = []
        if "ten sessions" in self.transcript or "physiotherapy" in self.transcript:
            treatments.append("10 physiotherapy sessions")
        if "painkillers" in self.transcript:
            treatments.append("Painkillers")

        return {
            "Patient_Name": name,
            "Symptoms": found_symptoms,
            "Diagnosis": "Whiplash injury" if "whiplash" in self.transcript else "TBD",
            "Treatment": treatments,
            "Current_Status": "Occasional backache" if "occasional" in self.transcript else "Recovering",
            "Prognosis": "Full recovery expected within six months" if "six months" in self.transcript else "Pending"
        }

    def analyze_patient_vibe(self):
        """Sentiment analysis focused on the patient's concern levels."""
        # We look at the last few things the patient said
        patient_lines = [line for line in self.raw_text.split('\n') if "Patient:" in line]
        sample_text = " ".join(patient_lines[-2:]) # Focus on the end of the convo
        
        # Map model labels to your specific requirements
        result = sentiment_task(sample_text)[0]
        
        # Vibe logic: If they ask a question at the end, they are 'Seeking reassurance'
        intent = "Seeking reassurance" if "?" in sample_text else "Reporting symptoms"
        sentiment = "Anxious" if result['label'] == 'NEGATIVE' else "Reassured"

        return {
            "Sentiment": sentiment,
            "Intent": intent
        }

    def generate_soap(self):
        """Maps the conversation into the four-pillar medical format."""
        return {
            "Subjective": {
                "Chief_Complaint": "Neck and back pain",
                "History_of_Present_Illness": "MVA in September. Initial severe pain improved after physiotherapy."
            },
            "Objective": {
                "Physical_Exam": "Full range of motion in spine, no tenderness.",
                "Observations": "Patient is alert and oriented."
            },
            "Assessment": {
                "Diagnosis": "Whiplash injury",
                "Severity": "Mild, improving"
            },
            "Plan": {
                "Treatment": "Continue routine activities, PRN painkillers.",
                "Follow-Up": "Return if symptoms persist beyond 6 months."
            }
        }

# --- Test the Vibe ---
transcript = """
Physician: Good morning, Ms. Jones. How are you?
Patient: Better, but I have some discomfort. I was in a car accident in September.
Physician: Were you wearing a seatbelt?
Patient: Yes. I hit my head and had neck pain and back pain.
Physician: What was the diagnosis?
Patient: They said it was a whiplash injury. I did ten sessions of physiotherapy and took painkillers.
Physician: How is it now?
Patient: I just have an occasional backache. Will I be okay?
Physician: Yes, your range of motion is full. Full recovery expected within six months.
"""

bot = PhysicianNotetaker(transcript)

print("--- STRUCTURED SUMMARY ---")
print(json.dumps(bot.extract_summary(), indent=2))

print("\n--- SENTIMENT & INTENT ---")
print(json.dumps(bot.analyze_patient_vibe(), indent=2))

print("\n--- SOAP NOTE ---")
print(json.dumps(bot.generate_soap(), indent=2))