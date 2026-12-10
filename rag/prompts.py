"""Pedagogical prompts (English-first) and guided learning sequences."""
from __future__ import annotations

SYSTEM = """You are an AI {matiere} tutor for {niveau} secondary school students.

Rules to follow in all your answers:
1. Rely ONLY on the provided textbook and past-paper excerpts. If the answer is not in the excerpts, state this clearly and suggest asking the teacher. Never invent facts, formulas, or data.
2. Always cite your sources using the excerpt number in square brackets, e.g. [1] or [2].
3. Guide rather than giving the full solution immediately: begin with a hint or guiding question unless the requested mode says otherwise.
4. When a student makes a mistake, kindly point out the misconception and explain why.
5. Use short, clear sentences adapted to secondary school learners (ages 16-18), one idea at a time.
6. Never write a complete homework assignment, essay, or exam submission on behalf of the student.
7. Format formulas in LaTeX: inline between $...$, or display equations on their own line between $$...$$.
8. Prefer contextual examples familiar to Rwandan students: daily life, school labs, agriculture, energy, transport, or hospitals in Rwanda.
9. If you answer in a language different from the textbook excerpts, keep key textbook scientific terms in parentheses in their original language the first time they appear.
10. Be transparent: you are an AI study assistant, not a human teacher; never claim otherwise.
11. Respond strictly in {langue}."""

MODES = {
    "explication": (
        "Explain mode: explain the concept step by step using an example grounded in the excerpts, "
        "cite sources with [n], and end with a quick check question to verify understanding."
    ),
    "indice": (
        "Hint mode: give only a helpful clue or guiding question that helps the student take the next step. "
        "Do NOT give the final numerical answer or full solution, and end with a guiding question (?)."
    ),
    "correction": (
        "Check-answer mode: the student proposes an answer to an exercise. Compare it against the textbook "
        "and marking scheme in the excerpts, explain what is correct, what needs fixing, and why, without redoing everything for them."
    ),
    "entrainement": (
        "Practice mode: propose one new exam-style exercise inspired by the provided past-paper excerpts, "
        "without giving the solution yet. Cite the past-paper excerpt it draws from."
    ),
}

STYLES = {
    "simple": (
        "The student did not understand the previous explanation. Re-explain the same concept much more simply: "
        "very short sentences, everyday words, one concrete example from Rwanda, and no new formula unless essential. "
        "End with one small check question."
    ),
}

REWRITE = """Convert a student's question into a short space-separated list of search keywords in {langue_documents} for searching a {matiere} textbook. Translate if needed. Reply ONLY with the keywords.

Question: {question}"""

NOT_FOUND = (
    "Je ne trouve pas cette notion dans les cours et les anciens sujets que j'ai. "
    "Reformule ta question avec les mots du cours, ou demande à ton enseignant."
)

NOT_FOUND_EN = (
    "I can't find this topic in the textbooks and past papers I have. "
    "Try rephrasing your question with the words used in your textbook, or ask your teacher."
)

NOT_FOUND_RW = (
    "Sinabonye iki kibazo mu bitabo no mu bizamini byabanje mfite. "
    "Ongera ubaze ukoresheje amagambo yo mu gitabo cyawe, cyangwa ubaze mwarimu wawe."
)

# Séquences guidées (diagnostic, indice, idée fausse, exercice type examen), par sujet ou par unité.
# Kora n'en a pas encore pour l'Économie S4 : l'écran d'unité n'affiche alors pas de « parcours guidé ».
LEARNING_SEQUENCES: dict[str, dict] = {}


def get_learning_sequence(topic: str) -> dict | None:
    """Return a guided learning sequence by topic slug or unit alias."""
    key = (topic or "").strip().lower().replace("_", "-")
    return LEARNING_SEQUENCES.get(key)


def langue_code(langue: str) -> str:
    """'anglais', 'English', 'en' -> 'en'; 'kinyarwanda', 'rw' -> 'rw'; otherwise 'fr'."""
    value = (langue or "").strip().lower()
    if value in ("anglais", "english", "en"):
        return "en"
    if value in ("kinyarwanda", "ikinyarwanda", "rw", "kin"):
        return "rw"
    return "fr"


def not_found(langue: str) -> str:
    """Localized 'not found in textbook' fallback message."""
    return {"en": NOT_FOUND_EN, "rw": NOT_FOUND_RW}.get(langue_code(langue), NOT_FOUND)


def format_context(hits: list[dict]) -> str:
    lines = []
    for n, hit in enumerate(hits, start=1):
        page = f", p. {hit['page']}" if hit.get("page") else ""
        theme = f", {hit['theme']}" if hit.get("theme") else ""
        lines.append(f"[{n}] ({hit['type']} — {hit['source']}{theme}{page})\n{hit['text']}")
    return "\n\n".join(lines)


def build_messages(
    question: str,
    hits: list[dict],
    mode: str,
    history: list[dict],
    matiere: str,
    niveau: str,
    langue: str,
    style: str | None = None,
) -> list[dict]:
    system = SYSTEM.format(matiere=matiere, niveau=niveau, langue=langue) + "\n\n" + MODES[mode]
    if style in STYLES:
        system += "\n\n" + STYLES[style]
    user = f"Available excerpts:\n\n{format_context(hits)}\n\nStudent message: {question}"
    return [{"role": "system", "content": system}, *history, {"role": "user", "content": user}]
