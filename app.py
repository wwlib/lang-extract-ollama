from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import langextract as lx
import textwrap
import json
from typing import Dict, Any

app = FastAPI(title="LangExtract Medical Entity Extraction Service")
templates = Jinja2Templates(directory="templates")

# Define the extraction task with a prompt
MEDICAL_PROMPT = textwrap.dedent("""
    Extract medical entities from the text, such as:
    - Patient name
    - Disease
    - Medication
    - Dosage
    - Treatment duration
    Use the exact text for extraction. Provide attributes for each entity.
""")

# Provide a few-shot example to guide the model
MEDICAL_EXAMPLES = [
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

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main page with input form"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/extract", response_class=HTMLResponse)
async def extract_entities(request: Request, input_text: str = Form(...)):
    """Extract medical entities from the provided text"""
    
    try:
        # Perform extraction using Ollama and Gemma 3
        result = lx.extract(
            text_or_documents=input_text,
            prompt_description=MEDICAL_PROMPT,
            examples=MEDICAL_EXAMPLES,
            model_id="gemma3:latest"  # Specify the Gemma 3 model loaded in Ollama
        )
        
        # Format results for display
        extractions = []
        for extraction in result.extractions:
            extraction_data = {
                "class": extraction.extraction_class,
                "text": extraction.extraction_text,
                "attributes": extraction.attributes,
                "position": "N/A"
            }
            
            # Handle position information
            if hasattr(extraction, 'char_interval') and extraction.char_interval:
                extraction_data["position"] = f"{extraction.char_interval.start_pos}-{extraction.char_interval.end_pos}"
            
            extractions.append(extraction_data)
        
        return templates.TemplateResponse("results.html", {
            "request": request,
            "input_text": input_text,
            "extractions": extractions,
            "success": True
        })
        
    except Exception as e:
        return templates.TemplateResponse("results.html", {
            "request": request,
            "input_text": input_text,
            "extractions": [],
            "success": False,
            "error": str(e)
        })

@app.get("/api/extract")
async def extract_api(text: str):
    """API endpoint for programmatic access"""
    
    try:
        result = lx.extract(
            text_or_documents=text,
            prompt_description=MEDICAL_PROMPT,
            examples=MEDICAL_EXAMPLES,
            model_id="gemma3:latest"
        )
        
        extractions = []
        for extraction in result.extractions:
            extraction_data = {
                "class": extraction.extraction_class,
                "text": extraction.extraction_text,
                "attributes": extraction.attributes
            }
            
            if hasattr(extraction, 'char_interval') and extraction.char_interval:
                extraction_data["start_pos"] = extraction.char_interval.start_pos
                extraction_data["end_pos"] = extraction.char_interval.end_pos
            
            extractions.append(extraction_data)
        
        return {
            "success": True,
            "extractions": extractions,
            "input_text": text
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "input_text": text
        }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "LangExtract Medical Entity Extraction"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
