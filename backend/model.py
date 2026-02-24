from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

class ImageCaptioner:
    def __init__(self):
        self.processor = None
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def load_model(self):
        if self.model is None:
            print(f"Loading BLIP Large model on {self.device}...")
            self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-large")
            self.model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-large").to(self.device)
            print("Model loaded successfully.")

    def generate_caption(self, image: Image.Image):
        if self.model is None:
            self.load_model()
        
        # Generating caption without specific prompt text to avoid repetition
        inputs = self.processor(image, return_tensors="pt").to(self.device)
        
        out = self.model.generate(
            **inputs,
            max_length=70,       # Approx 2 lines
            min_length=30,       # Ensure it's not too short
            num_beams=5,         # Quality
            repetition_penalty=1.5,
            no_repeat_ngram_size=2,
            early_stopping=True
        )
        caption = self.processor.decode(out[0], skip_special_tokens=True)
        return caption

captioner = ImageCaptioner()
