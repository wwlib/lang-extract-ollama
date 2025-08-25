#!/bin/bash

echo "Starting LangExtract Medical Entity Extraction Web Service..."
echo "Make sure you have activated your conda environment: conda activate myenv"
echo "Make sure Ollama is running with Gemma 3 model loaded"
echo ""

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "⚠️  Warning: Ollama doesn't seem to be running on localhost:11434"
    echo "   Please start Ollama with: ollama serve"
    echo "   And make sure Gemma 3 is available: ollama pull gemma3:latest"
    echo ""
fi

echo "Starting web service on http://localhost:8001"
python app.py
