# LangExtract Hello World Web Service

A hello world example demonstrating Google's LangExtract library with a web interface, using Ollama and the Gemma 3 model. This example focuses on medical entity extraction but can be easily adapted for any type of structured data extraction.

![LangExtract Ollama Web Service Screenshot](docs/img/lang-extract-ollama-1.png)

## 🎯 Overview

This project serves as a **hello world example** for Google's LangExtract library, demonstrating how to build a complete web service for structured data extraction from unstructured text. While the current implementation focuses on medical entity extraction, **the framework can be easily adapted for any domain** by simply modifying the prompts and examples.

**Current medical extraction example includes:**
- Patient names and demographics
- Medical conditions/diseases
- Medications and dosages
- Treatment durations
- Other medical attributes

**Easy customization for other domains:**
- Legal documents (contracts, parties, dates, terms)
- Financial reports (companies, amounts, transactions)
- Research papers (authors, methodologies, findings)
- News articles (people, organizations, events)
- Product reviews (features, ratings, sentiments)
- And much more...

The service uses Google's LangExtract library with the locally-hosted Gemma 3 model via Ollama for high-quality entity extraction without requiring external API calls.

## 🚀 Features

- **LangExtract Hello World**: Complete example showing how to integrate LangExtract into a web application
- **Domain Flexibility**: Easy to adapt for any type of entity extraction (legal, financial, research, etc.)
- **Medical Entity Demo**: Current implementation showcases healthcare-related entity recognition
- **Local Processing**: All processing happens locally using Ollama - no external API calls
- **Real-time Results**: Fast extraction with highlighted results and entity attributes

## 📋 Prerequisites

- **Python 3.9+**: Required for LangExtract compatibility
- **Ollama**: Installed and running locally
- **Gemma 3 Model**: Downloaded via Ollama (`ollama pull gemma3:latest`)
- **Conda Environment**: Recommended for package management

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd lang-extract-ollama
   ```

2. **Set up environment:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

    **Alternate: conda virtual environment**

    ```bash
    conda create -n myenv python=3.9
    conda activate myenv
    ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Ollama is running with Gemma 3:**
   ```bash
   ollama serve
   ollama pull gemma3:latest  # if not already downloaded
   ```

## 🚀 Quick Start

### Option 1: Using the startup script
```bash
conda activate myenv
./start_service.sh
```

### Option 2: Direct Python execution
```bash
conda activate myenv
python app.py
```

The web service will be available at: `http://localhost:8001`

## 💻 Usage

### Web Interface

1. Navigate to `http://localhost:8001` in your browser
2. Enter medical text in the input form
3. Click "Extract Entities" to see results
4. View extracted entities with their attributes and source positions

### API Usage

**Extract entities via GET request:**
```bash
curl "http://localhost:8001/api/extract?text=Patient John Doe has diabetes and takes Metformin 500mg daily"
```

**Health check:**
```bash
curl http://localhost:8001/health
```

### Command Line Testing

Test the extraction engine directly:
```bash
conda activate myenv
python extract.py
```

## 📁 Project Structure

```
lang-extract-ollama/
├── app.py                 # FastAPI web service
├── extract.py             # Command-line extraction script
├── requirements.txt       # Python dependencies
├── start_service.sh       # Startup script
├── README.md             # This file
├── docs/                 # Documentation
│   ├── agent-chat-aug-25-2025.md
│   └── README-orig-grok.md
└── templates/            # HTML templates
    ├── index.html        # Input form
    └── results.html      # Results display
```

## 🔧 Configuration

The service is configured to use:
- **Model**: `gemma3:latest` (locally hosted via Ollama)
- **Port**: 8001 (configurable in `app.py`)
- **Host**: 0.0.0.0 (accepts connections from any interface)

**To adapt for different domains:**
1. Modify the prompt in `MEDICAL_PROMPT` (in `app.py`) to describe your target entities
2. Update the examples in `MEDICAL_EXAMPLES` with relevant training data for your domain
3. Optionally rename variables and update the UI text to match your use case

**Example customization for legal documents:**
```python
LEGAL_PROMPT = """
Extract legal entities from the text, such as:
- Party names (plaintiff, defendant, client)
- Contract terms and conditions
- Important dates and deadlines
- Legal references and citations
"""
```

## 📊 Example Output

Input text:
```
Patient Alice Johnson, 45 years old, with a history of type 2 diabetes, 
has been prescribed Metformin 500mg twice daily for 3 months.
```

Extracted entities:
- **Patient**: Alice Johnson (age: 45 years old)
- **Disease**: type 2 diabetes (type: chronic)
- **Medication**: Metformin (dose: 500mg, frequency: twice daily, duration: 3 months)

## 🔍 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Web interface home page |
| `/extract` | POST | Form-based entity extraction |
| `/api/extract` | GET | API endpoint for extraction |
| `/health` | GET | Service health check |

## 🛠️ Dependencies

- **langextract**: Google's entity extraction library
- **fastapi**: Modern web framework for APIs
- **uvicorn**: ASGI server for FastAPI
- **jinja2**: HTML templating engine
- **python-multipart**: Form data handling

## 🐛 Troubleshooting

**Common issues:**

1. **Port already in use**: Change the port in `app.py` from 8001 to another port
2. **Ollama not running**: Ensure `ollama serve` is running
3. **Model not found**: Verify Gemma 3 is installed with `ollama list`
4. **Import errors**: Ensure conda environment is activated and dependencies installed

**Check Ollama models:**
```bash
ollama list
```

**Verify service health:**
```bash
curl http://localhost:8001/health
```

## 📈 Performance

- **Model**: Gemma 3 (3.3GB) provides excellent quality/performance balance
- **Local Processing**: No external API dependencies
- **Response Time**: Typically 1-3 seconds per extraction depending on text length

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Please refer to the license file for details.

## 🙏 Acknowledgments

- **Google LangExtract**: Powerful entity extraction framework that makes structured data extraction accessible
- **Ollama**: Local LLM hosting platform enabling privacy-focused AI applications
- **Gemma 3**: High-quality language model perfect for entity recognition tasks

This hello world example demonstrates the ease of integrating LangExtract into web applications for any domain-specific extraction needs.