from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

class Ensemble:
    def __init__(self):
        # Pretrained sentiment model from Hugging Face (binary: positive/negative)
        model_name = "distilbert-base-uncased-finetuned-sst-2-english"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)

    def predict(self, text: str):
        if not text:
            return {"score": 0.0, "label": "neutral", "confidence": 0.0}
        
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True)
        outputs = self.model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1).detach().numpy()[0]
        
        negative_prob, positive_prob = probs
        score = positive_prob - negative_prob   # sentiment polarity
        label = "negative" if negative_prob > positive_prob else "positive"
        confidence = float(max(positive_prob, negative_prob))
        
        return {
            "score": float(score),
            "label": label,
            "confidence": confidence
        }
