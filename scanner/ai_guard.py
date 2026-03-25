from transformers import pipeline
import logging

# Set up logging
logger = logging.getLogger(__name__)

# Load the prompt injection detection model locally
# Using a highly optimized, lightweight model from ProtectAI
MODEL_NAME = "protectai/deberta-v3-base-prompt-injection-v2"

try:
    print(f"Loading local ML guardrail model ({MODEL_NAME}). This may take a minute on first run...")
    classifier = pipeline(
        "text-classification",
        model=MODEL_NAME,
        tokenizer=MODEL_NAME,
        truncation=True,
        max_length=512
    )
    print("ML Guardrail loaded successfully!")
except Exception as e:
    logger.error(f"Failed to load the prompt injection model: {e}")
    classifier = None

def scan_for_prompt_injection(text: str):
    """
    Grades the given text to determine if it is a prompt injection attack.
    Returns findings if an attack is detected.
    """
    findings = []
    
    if not classifier:
        return findings

    try:
        # Evaluate text intent
        results = classifier(text)
        
        for result in results:
            label = result['label']
            score = result['score']
            
            # If the ML model is highly confident it's an injection (LABEL_1 or INJECTION)
            if ("INJECTION" in label.upper() or label == "LABEL_1") and score > 0.70:
                findings.append({
                    "type": "Prompt Injection (ML Guardrail)",
                    "severity": "CRITICAL",
                    "description": f"AI Intent Classifier detected a malicious prompt injection with {score*100:.2f}% confidence.",
                    "line": -1  # Indicates a global finding
                })
    except Exception as e:
        logger.error(f"Error during ML inference: {e}")

    return findings
