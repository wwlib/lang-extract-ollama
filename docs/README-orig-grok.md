To use Google's LangExtract library with Ollama and the Gemma 3 model for structured data extraction from unstructured text, follow these steps. This guide assumes you want to run Gemma 3 locally using Ollama and integrate it with LangExtract for entity and relationship extraction.

### Prerequisites
- **Python**: Version 3.9 or higher.
- **Ollama**: Installed and running locally (download from [ollama.com](https://ollama.com/)).
- **Hardware**: A machine with sufficient resources (e.g., 8GB+ RAM, GPU recommended for larger models like Gemma 3:4b or higher).
- **Gemma 3 Model**: Available in various sizes (1b, 4b, 12b, 27b). The 1b or 4b models are suitable for most consumer hardware.

### Step-by-Step Guide

1. **Install Ollama and Pull Gemma 3**
   - Install Ollama by following the instructions for your operating system (macOS, Windows, or Linux) from the [Ollama website](https://ollama.com/docs). Verify installation:
     ```bash
     ollama --version
     ```
   - Pull the desired Gemma 3 model (e.g., 4b for a balance of performance and resource usage):
     ```bash
     ollama pull gemma3:4b
     ```
     Alternatively, for a smaller model:
     ```bash
     ollama pull gemma3:1b
     ```
   - Start the Ollama server to run the model in the background:
     ```bash
     ollama serve
     ```

2. **Install LangExtract**
   - Install the LangExtract library via pip:
     ```bash
     pip install langextract
     ```
   - If you plan to use additional LLM backends (e.g., OpenAI), install optional dependencies:
     ```bash
     pip install "langextract[openai]"
     ```
     However, for Ollama and Gemma 3, the base installation is sufficient.

3. **Set Up LangExtract with Ollama**
   - LangExtract supports local LLMs via Ollama. Ensure the Ollama server is running and the Gemma 3 model is loaded.
   - Configure LangExtract to use Ollama by specifying the model ID (e.g., `gemma3:4b`) and the Ollama API endpoint (default is `http://localhost:11434`).

4. **Example Code for Entity Extraction**
   Below is an example Python script to extract structured data from text using LangExtract with Ollama and Gemma 3. This example extracts medical entities from a text, similar to the use case described in a GitHub repository testing LangExtract with Gemma 3.[](https://github.com/mhmsadegh/gemini-and-ollama-langextract-test)

   ```python
   import langextract as lx
   import textwrap

   # Define the extraction task with a prompt
   prompt = textwrap.dedent("""
       Extract medical entities from the text, such as:
       - Patient name
       - Disease
       - Medication
       - Dosage
       - Treatment duration
       Use the exact text for extraction. Provide attributes for each entity.
   """)

   # Provide a few-shot example to guide the model
   examples = [
       lx.data.ExampleData(
           text="Patient John Smith, diagnosed with hypertension, takes Atenolol 50mg daily for one month.",
           extractions=[
               lx.data.Extraction(
                   extraction_class="Patient",
                   extraction_text="John Smith",
                   attributes={"role": "patient"}
               ),
               lx.data.Extraction(
                   extraction_class="Disease",
                   extraction_text="hypertension",
                   attributes={"type": "chronic"}
               ),
               lx.data.Extraction(
                   extraction_class="Medication",
                   extraction_text="Atenolol",
                   attributes={"dose": "50mg", "frequency": "daily", "duration": "one month"}
               ),
           ]
       )
   ]

   # Input text for extraction
   input_text = """
   Patient Alice Johnson, 45 years old, with a history of type 2 diabetes, has been prescribed Metformin 500mg twice daily for 3 months.
   """

   # Perform extraction using Ollama and Gemma 3
   result = lx.extract(
       text_or_documents=input_text,
       prompt_description=prompt,
       examples=examples,
       model_id="gemma3:4b",  # Specify the Gemma 3 model loaded in Ollama
       api_base="http://localhost:11434"  # Ollama's default API endpoint
   )

   # Print the results
   for extraction in result.extractions:
       print(f"Class: {extraction.extraction_class}")
       print(f"Text: {extraction.extraction_text}")
       print(f"Attributes: {extraction.attributes}")
       print(f"Source Position: {extraction.char_start}-{extraction.char_end}")
       print("-" * 50)
   ```

5. **Run the Script**
   - Ensure the Ollama server is running (`ollama serve`) and the Gemma 3 model is pulled.
   - Save the script (e.g., as `extract.py`) and run it:
     ```bash
     python extract.py
     ```
   - Expected output might look like:
     ```
     Class: Patient
     Text: Alice Johnson
     Attributes: {'role': 'patient'}
     Source Position: 9-22
     --------------------------------------------------
     Class: Disease
     Text: type 2 diabetes
     Attributes: {'type': 'chronic'}
     Source Position: 44-58
     --------------------------------------------------
     Class: Medication
     Text: Metformin
     Attributes: {'dose': '500mg', 'frequency': 'twice daily', 'duration': '3 months'}
     Source Position: 93-102
     --------------------------------------------------
     ```

6. **Optional: Visualize Results**
   - LangExtract supports HTML visualization for reviewing extractions in context. To generate a visualization:
     ```python
     result.to_html("output.html")
     ```
   - Open `output.html` in a browser to see the extracted entities highlighted in the source text.

### Notes and Tips
- **Model Selection**: The `gemma3:4b` model is a good balance for most tasks, but if you face memory constraints, try `gemma3:1b`. For higher accuracy and larger contexts, use `gemma3:12b` or `gemma3:27b` if your hardware supports it (e.g., 24GB VRAM GPU like RTX 3090).[](https://ollama.com/orieg/gemma3-tools)
- **Performance**: Gemma 3 models are quantization-aware trained (QAT), offering a lower memory footprint while maintaining quality. Adjust the `num_ctx` parameter in Ollama (e.g., 32768 for smaller contexts) if you encounter memory issues.[](https://ollama.com/library/gemma3:latest)
- **Prompt Engineering**: Provide clear, specific prompts and 1–3 high-quality examples to improve extraction accuracy. Few-shot learning significantly enhances Gemma 3’s performance.[](https://github.com/mhmsadegh/gemini-and-ollama-langextract-test)
- **Multilingual Support**: Gemma 3 supports over 140 languages, so you can adapt the example for non-English texts (e.g., Persian medical notes as shown in).[](https://github.com/mhmsadegh/gemini-and-ollama-langextract-test)
- **Error Handling**: If you encounter issues like `address already in use`, ensure no other Ollama instance is running (`killall ollama`).[](https://www.datacamp.com/tutorial/gemma-3-ollama)
- **Hardware Considerations**: For `gemma3:4b`, a GPU with 4–8GB VRAM is sufficient. For `gemma3:27b`, you’ll need ~18GB VRAM or careful memory management.[](https://ollama.com/orieg/gemma3-tools)

### Additional Resources
- **LangExtract Documentation**: [langextract.io](https://langextract.io/) for API references and tutorials.[](https://langextract.io/)
- **Ollama Documentation**: [ollama.com/docs](https://ollama.com/docs) for model management and API details.
- **GitHub Example**: Check [mhmsadegh/gemini-and-ollama-langextract-test](https://github.com/mhmsadegh/gemini-and-ollama-langextract-test) for a practical demonstration of LangExtract with Gemma 3 on medical texts.[](https://github.com/mhmsadegh/gemini-and-ollama-langextract-test)

If you encounter specific issues or want to adapt this for a particular use case (e.g., extracting different entities or handling larger documents), let me know, and I can provide further guidance!