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
    model_id="gemma3:latest"  # Specify the Gemma 3 model loaded in Ollama
)

# Print the results
for extraction in result.extractions:
    print(f"Class: {extraction.extraction_class}")
    print(f"Text: {extraction.extraction_text}")
    print(f"Attributes: {extraction.attributes}")
    if hasattr(extraction, 'char_interval') and extraction.char_interval:
        print(f"Source Position: {extraction.char_interval.start_pos}-{extraction.char_interval.end_pos}")
    else:
        print("Source Position: N/A")
    print("-" * 50)

# Optional: Visualize results
# result.to_html("output.html")
# print("Extraction results saved to output.html")
