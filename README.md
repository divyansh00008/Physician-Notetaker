
🩺 AI Physician Notetaker
An NLP pipeline designed to transform doctor-patient dialogues into structured clinical data using Named Entity Recognition (NER) and Sentiment Analysis.

🚀 Getting Started
1. Prerequisites
    Python 3.8+
    pip (Python package manager)

2. Environment Setup
  >>It is recommended to use a virtual environment to keep dependencies isolated and avoid conflicts.

   Windows:

    python -m venv venv
    .\venv\Scripts\activate

   macOS/Linux:

    python3 -m venv venv
    source venv/bin/activate

3. Installation
 >>Install the required NLP libraries and download the specialized language model:

     pip install -r requirements.txt
     
     python -m spacy download en_core_web_sm

4. Running the Application
 >> Process the sample transcript and generate the JSON output by running:

    python main.py


🛠️ Technical Approach & Features
 >>Named Entity Recognition (NER): Utilizes spaCy to extract medical entities including Symptoms, Treatments, and Prognosis.

 >>Sentiment & Intent Analysis: Employs Transformer-based logic to detect patient emotional states (Anxious vs. Reassured).

 >>Automated SOAP Generation: Maps extracted data into the clinical standard Subjective, Objective, Assessment, and Plan format.


 📝 Assignment Discussion

Q: How would you handle ambiguous or missing medical data in the transcript?
    Answer: I would use contextual imputation to infer details from previous turns and implement a "human-in-the-loop" flag for low-confidence scores. For missing units (e.g., "I took 500 of Tylenol"), I would use medical entity linking to map the value to "mg".

Q: What pre-trained NLP models would you use for medical summarization? 
   Answer: While BART or T5 are excellent for general logic, I would recommend ClinicalT5 or BioBART as they are pre-trained on medical corpora like PubMed and MIMIC-III, reducing hallucinations.

Q: How would you fine-tune BERT for medical sentiment detection?
  Answer : I would use Domain Adaptation on labeled datasets like HealthCareMagic. This allows the model to learn the specific emotional vocabulary used in medical distress, which differs from general social media sentiment.

Q: What datasets would you use for training a healthcare-specific sentiment model?
Answer :HealthCareMagic & iTrust:** These datasets contain real patient-doctor dialogues, providing the "vocabulary of distress" unique 
        to  medicine.
        MTSamples:** Provides examples of professional clinical tones and formal documentation.
        IEMOCAP (Medical subset):** For identifying emotional shifts in conversation.

Q: How would you train an NLP model to map medical transcripts into SOAP format? 
  Answer : The most effective method is Sentence Classification. By tagging each line of the transcript as S, O, A, or P before generating the summary, we ensure the final note maintains clinical logic and structural integrity.

Q: What rule-based or deep-learning techniques would improve the accuracy of SOAP note generation?
 Answer: To bridge the gap between raw transcription and clinical-grade documentation, I would implement a hybrid approach combining Rule-Based "guardrails" with Deep Learning synthesis:

- **Deep Learning: Sentence-Level Classification:** Before summarization, a transformer model (like ClinicalBERT) classifies each dialogue turn into S, O, A, or P categories. This prevents "data leakage," ensuring that subjective patient complaints do not accidentally appear in the Objective examination section.
- **Rule-Based: Negation Detection (NegEx):** Utilizing trigger-word algorithms to ensure that "denied symptoms" (e.g., "No history of chest pain") are correctly interpreted and not listed as active symptoms, which is a common failure point for general LLMs.
- **Deep Learning: Chain-of-Thought (CoT) Prompting:** Guiding the model to first extract clinical entities (symptoms, vitals, meds) and then synthesize them into the SOAP format. This two-step reasoning process significantly reduces hallucinations.
- **Rule-Based: Ontology Mapping:** Linking extracted terms to standardized medical codes (**SNOMED-CT** or **ICD-10**) to ensure the "Assessment" and "Plan" use professional, billable terminology rather than colloquial patient language.

