from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
import pandas as pd

from app.normalizer.bank_statement import normalize_statement
from app.analytics.behavior import analyze_behavior
from app.insights.personality import generate_personality
from app.ai.llm_insights import generate_ai_insight
from app.parsers.pdf_parser import parse_bank_pdf

router = APIRouter()

@router.post("/upload-statement")
async def upload_statement(
    file: UploadFile = File(...),
    pdf_password: Optional[str] = Form(None)
):
    filename = file.filename.lower() # type: ignore

    try:
        if filename.endswith(".csv"):
            raw_df = pd.read_csv(file.file)

        elif filename.endswith(".pdf"):
            raw_df = parse_bank_pdf(file.file, pdf_password)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported file format. Upload CSV or PDF."
            )

        clean_df = normalize_statement(raw_df)
        metrics = analyze_behavior(clean_df)
        insights = generate_personality(metrics)
        try:
            ai_insight = generate_ai_insight(metrics)
        except Exception:
            ai_insight = "AI insights available in local mode only."

        return {
            "message": "Spend DNA generated",
            "metrics": metrics,
            "insights": insights,
            "ai_insight": ai_insight
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
