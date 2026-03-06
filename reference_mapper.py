from pdf_processor import extract_pdf_content
from llm_engine import ask_llm


def find_reference_sentence(ref, sentences):
    candidates = []

    for s in sentences:
        # make matching safer (case insensitive)
        if ref.lower() in s["text"].lower():
            candidates.append(s)

    if not candidates:
        return None

    # pick the longest descriptive sentence
    candidates.sort(key=lambda x: len(x["text"]), reverse=True)
    return candidates[0]


def calculate_relevance(ref_id, sentence_text):

    prompt = f"""
You are evaluating how well a research paper sentence explains a visual reference.

Reference: {ref_id}

Sentence:
{sentence_text}

Return ONLY a number between 0 and 1 indicating
how clearly this sentence explains the reference.
"""

    score = ask_llm(prompt)

    try:
        return round(float(score.strip()), 2)
    except:
        return 0.0


def clean_summary(text):
    text = text.strip()
    text = text.replace("response:", "")
    text = text.replace("Response:", "")
    return text.strip()


def map_references(pdf_path):

    sentences, tables, figures = extract_pdf_content(pdf_path)

    results = []
    seen = set()

    # ---------- TABLES ----------
    for table in tables:

        table_id = table.strip()

        if table_id in seen:
            continue

        seen.add(table_id)

        sentence = find_reference_sentence(table_id, sentences)

        if not sentence:
            continue

        sentence_text = sentence["text"]

        prompt = f"""
You are helping map references in a research paper.

Explain clearly in ONE sentence what {table_id} represents,
based ONLY on this sentence:

{sentence_text}

Do NOT mention figures.
Do NOT guess missing data.
Be precise.
"""

        summary = clean_summary(ask_llm(prompt))

        relevance = calculate_relevance(table_id, sentence_text)

        results.append({
            "type": "Table",
            "id": table_id,
            "summary": summary,
            "reference_text": sentence_text,
            "page": sentence["page"],
            "confidence": relevance
        })



    # ---------- FIGURES ----------
    for figure in figures:

        figure_id = figure.strip()

        if figure_id in seen:
            continue

        seen.add(figure_id)

        sentence = find_reference_sentence(figure_id, sentences)

        if not sentence:
            continue

        sentence_text = sentence["text"]

        prompt = f"""
You are helping map references in a research paper.

Explain clearly in ONE sentence what {figure_id} represents,
based ONLY on this sentence:

{sentence_text}

Do NOT mention tables.
Do NOT guess missing data.
Be precise.
"""

        summary = clean_summary(ask_llm(prompt))

        relevance = calculate_relevance(figure_id, sentence_text)

        results.append({
            "type": "Figure",
            "id": figure_id,
            "summary": summary,
            "reference_text": sentence_text,
            "page": sentence["page"],
            "confidence": relevance
        })

    return results