import pdfplumber
import pandas as pd

def parse_bank_pdf(file, password: str | None = None) -> pd.DataFrame:
    rows = []

    try:
        with pdfplumber.open(file, password=password) as pdf:
            for page in pdf.pages:
                table = page.extract_table()
                if not table:
                    continue

                headers = table[0]
                for row in table[1:]:
                    if any(row):
                        rows.append(dict(zip(headers, row)))

    except Exception as e:
        raise ValueError("Unable to open PDF. Check password or file format.")

    if not rows:
        raise ValueError("No tabular transaction data found in PDF.")

    return pd.DataFrame(rows)
