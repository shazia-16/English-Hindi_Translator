# English to Hindi Translator

An English-to-Hindi language translator built with **Python**, **Hugging Face Transformers**, and **Streamlit**. Translations are generated locally using the pre-trained MarianMT model [`Helsinki-NLP/opus-mt-en-hi`](https://huggingface.co/Helsinki-NLP/opus-mt-en-hi).

## Features

- Hugging Face `transformers` with MarianMT (Transformer-based neural machine translation)
- Real-time English-to-Hindi translation through an interactive Streamlit web UI
- NLP pipeline: tokenization, sequence generation (`model.generate`), and decoding
- CLI batch mode for translating sample sentences from the terminal

## Project Structure

```
english_to_hindi_translator/
├── app.py           # Streamlit web interface
├── translator.py    # Model loading and translation logic
├── requirements.txt
├── README.md
└── screenshot.png
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/shazia-16/english-to-hindi-translator.git
   cd english-to-hindi-translator
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   The first run downloads the Helsinki-NLP model weights from Hugging Face Hub (requires internet).

## Usage

### Web UI (recommended)

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`), enter English text, and click **Translate**.

### CLI batch mode

```bash
python translator.py
```

Translates 30 sample English sentences and prints English/Hindi pairs to the terminal.

## Tech Stack

| Component | Purpose |
|-----------|---------|
| Python | Application language |
| Hugging Face Transformers | MarianMT model and tokenizer |
| PyTorch | Model inference backend |
| Streamlit | Interactive web interface |
| SentencePiece / SacreMoses | Marian tokenizer dependencies |

## Example Output

![Translator Screenshot](screenshot.png)

## License

This project uses the Helsinki-NLP model; refer to the [model card](https://huggingface.co/Helsinki-NLP/opus-mt-en-hi) for licensing details.
