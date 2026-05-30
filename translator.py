"""English-to-Hindi translation using Helsinki-NLP MarianMT via Hugging Face Transformers."""

from __future__ import annotations

from transformers import MarianMTModel, MarianTokenizer

MODEL_NAME = "Helsinki-NLP/opus-mt-en-hi"

_tokenizer: MarianTokenizer | None = None
_model: MarianMTModel | None = None


def load_model() -> tuple[MarianTokenizer, MarianMTModel]:
    """Load and cache the MarianMT tokenizer and model."""
    global _tokenizer, _model
    if _tokenizer is None or _model is None:
        _tokenizer = MarianTokenizer.from_pretrained(MODEL_NAME)
        _model = MarianMTModel.from_pretrained(MODEL_NAME)
    return _tokenizer, _model


def translate_en_to_hi(sentences: list[str]) -> list[str]:
    """Translate English sentences to Hindi using tokenization and sequence generation."""
    if not sentences:
        return []

    tokenizer, model = load_model()
    translated: list[str] = []

    for sentence in sentences:
        text = sentence.strip()
        if not text:
            translated.append("")
            continue

        tokens = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
        generated = model.generate(**tokens)
        hindi_text = tokenizer.decode(generated[0], skip_special_tokens=True)
        translated.append(hindi_text)

    return translated


def translate_text(text: str) -> str:
    """Translate a single English string to Hindi."""
    results = translate_en_to_hi([text])
    return results[0] if results else ""


if __name__ == "__main__":
    english_sentences = [
        "Hello!",
        "How are you?",
        "I love programming.",
        "Python is great.",
        "This is a test.",
        "Good morning!",
        "Good night!",
        "See you later.",
        "I am learning AI.",
        "I want to travel.",
        "What is your name?",
        "My name is Shazia.",
        "I like music.",
        "I like dancing.",
        "Can you help me?",
        "This is easy.",
        "I am happy.",
        "I am sad.",
        "It is raining.",
        "It is sunny.",
        "I am hungry.",
        "I am tired.",
        "I like reading.",
        "I like painting.",
        "I like coding.",
        "I have a cat.",
        "I have a dog.",
        "Where are you?",
        "Thank you!",
        "Bye!",
    ]

    hindi_translations = translate_en_to_hi(english_sentences)

    for en, hi in zip(english_sentences, hindi_translations):
        print(f"{en} -> {hi}")
