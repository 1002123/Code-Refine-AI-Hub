from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from reportlab.platypus import SimpleDocTemplate, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from fastapi.responses import FileResponse
import uvicorn
import os
import uuid

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("❌ GROQ_API_KEY not found in .env file! Please add it.")

client = Groq(api_key=GROQ_API_KEY)


# -----------------------
# Models
# -----------------------
class CodeRequest(BaseModel):
    code: str
    language: str
    focus: list[str] = []

class TextRequest(BaseModel):
    text: str

class TranslateRequest(BaseModel):
    code: str
    fromLang: str
    toLang: str


# -----------------------
# Utility Function
# -----------------------
def ask_llm(system_prompt: str, user_prompt: str, temperature: float = 0.3) -> str:
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ Valid Groq model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=1024   # ✅ Increased from 300 so responses don't get cut off
        )
        return response.choices[0].message.content
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM Error: {str(e)}")


# -----------------------
# REVIEW
# -----------------------
@app.post("/review")
def review_code(request: CodeRequest):
    focus_str = ', '.join(request.focus) if request.focus else "general quality"
    prompt = f"Review this {request.language} code focusing on {focus_str}:\n\n{request.code}"
    result = ask_llm("You are a senior code reviewer. Give clear, actionable feedback.", prompt)
    return {"result": result}


# -----------------------
# REWRITE
# -----------------------
@app.post("/rewrite")
def rewrite_code(request: CodeRequest):
    prompt = f"Rewrite this {request.language} code with best practices and clean style:\n\n{request.code}"
    result = ask_llm("You are a professional code rewriter. Return only the improved code with brief comments.", prompt, 0.2)
    return {"result": result}


# -----------------------
# DEBUG
# -----------------------
@app.post("/debug")
def debug_code(request: CodeRequest):
    prompt = f"Find all bugs and fix this {request.language} code. Explain what was wrong:\n\n{request.code}"
    result = ask_llm("You are an expert debugger. Identify bugs clearly and provide the fixed code.", prompt)
    return {"result": result}


# -----------------------
# CODE GENERATION
# -----------------------
@app.post("/codegen")
def code_generation(request: CodeRequest):
    prompt = f"Generate {request.language} code for the following requirement:\n\n{request.code}"
    result = ask_llm("You are a software architect. Write clean, well-commented code.", prompt)
    return {"result": result}


# -----------------------
# TEXT GENERATION
# -----------------------
@app.post("/text")
def text_generation(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    result = ask_llm("You are a professional content writer. Write clear and engaging content.", request.text)
    return {"result": result}


# -----------------------
# SUMMARIZE
# -----------------------
@app.post("/summarize")
def summarize(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    prompt = f"Summarize this text concisely:\n\n{request.text}"
    result = ask_llm("You are a summarization expert. Be concise and accurate.", prompt)
    return {"result": result}


# -----------------------
# Q&A
# -----------------------
@app.post("/qa")
def qa(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    result = ask_llm("You are a knowledgeable assistant. Answer questions clearly and accurately.", request.text)
    return {"result": result}


# -----------------------
# SENTIMENT
# -----------------------
@app.post("/sentiment")
def sentiment(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    prompt = f"Analyze the sentiment of this text. State if it is Positive, Negative, or Neutral and explain why:\n\n{request.text}"
    result = ask_llm("You are a sentiment analysis expert.", prompt)
    return {"result": result}


# -----------------------
# RECOMMEND
# -----------------------
@app.post("/recommend")
def recommend(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input cannot be empty.")
    prompt = f"Give clear recommendations for:\n\n{request.text}"
    result = ask_llm("You are a helpful AI recommendation engine. Be specific and practical.", prompt)
    return {"result": result}


# -----------------------
# TRANSLATE
# -----------------------
@app.post("/translate")
def translate(request: TranslateRequest):
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty.")
    if not request.toLang or not request.toLang.strip():
        raise HTTPException(status_code=400, detail="Target language cannot be empty.")
    prompt = f"Translate this code from {request.fromLang} to {request.toLang}:\n\n{request.code}"
    result = ask_llm("You are an expert code translator. Return only the translated code with brief comments.", prompt)
    return {"result": result}


# -----------------------
# MULTIMODAL
# -----------------------
@app.post("/multimodal")
def multimodal(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input cannot be empty.")
    prompt = f"Analyze and explain this input in detail:\n\n{request.text}"
    result = ask_llm("You are a multimodal AI assistant. Provide a thorough and insightful analysis.", prompt)
    return {"result": result}


# -----------------------
# PDF EXPORT
# -----------------------
@app.post("/pdf")
def generate_pdf(request: TextRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Empty content")

    filename = f"{uuid.uuid4()}.pdf"
    filepath = os.path.join(os.getcwd(), filename)

    try:
        doc = SimpleDocTemplate(filepath, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = [Preformatted(request.text, styles["Code"])]
        doc.build(elements)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

    return FileResponse(
        path=filepath,
        media_type="application/pdf",
        filename="output.pdf"
    )


# -----------------------
# Health Check ✅ NEW
# -----------------------
@app.get("/")
def health_check():
    return {"status": "✅ CodeRefine AI Hub backend is running!"}


if __name__ == "__main__":
    print("🚀 Starting CodeRefine AI Hub backend...")
    print("📡 Server will be available at: http://127.0.0.1:8000")
    print("📖 API docs at: http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)