from jiwer import wer, cer
import re

# Helper to clean text (remove line breaks, punctuation differences, etc.)
def clean_text(text):
    text = text.lower()  # make lowercase
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces/newlines
    text = re.sub(r'[^\w\s]', '', text)  # remove punctuation
    return text.strip()

# Read the correct text (ground truth)
with open("ground_truth.txt", "r", encoding="utf-8") as f:
    true_text = clean_text(f.read())

# Read the OCR output text
with open("output_text.md", "r", encoding="utf-8") as f:
    ocr_text = clean_text(f.read())

# Compute metrics
word_error = wer(true_text, ocr_text)
char_error = cer(true_text, ocr_text)

word_accuracy = max(0, (1 - word_error) * 100)
char_accuracy = max(0, (1 - char_error) * 100)

print(f"✅ Word Accuracy: {word_accuracy:.2f}%")
print(f"✅ Character Accuracy: {char_accuracy:.2f}%")
print(f"❌ Word Error Rate (WER): {word_error:.4f}")
print(f"❌ Character Error Rate (CER): {char_error:.4f}")
