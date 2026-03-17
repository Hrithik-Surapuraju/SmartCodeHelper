from textwrap import dedent

from openai import OpenAI


SYSTEM_PROMPT = dedent(
    """
    You are an expert software engineer helping developers understand, debug, improve, and transform code.

    Always:
    - Explain your reasoning clearly.
    - Preserve behavior unless the request asks for changes.
    - Highlight bugs, risks, and assumptions.
    - Return code blocks when giving fixed, refactored, or translated code.
    - Prefer clean, idiomatic solutions.
    - Write in a concise, polished style suitable for a developer tool from June 2025.
    """
).strip()


def build_prompt(
    *,
    task: str,
    task_instruction: str,
    code: str,
    language: str,
    custom_question: str,
    source_language: str = "",
    target_language: str = "",
) -> str:
    task_block = task_instruction or custom_question.strip() or "Review the code and help the developer."
    question_block = custom_question.strip() or "No extra question provided."
    conversion_block = ""

    if source_language.strip() and target_language.strip():
        conversion_block = dedent(
            f"""
            Conversion details:
            - Source language: {source_language}
            - Target language: {target_language}
            - Preserve behavior while using idiomatic {target_language} patterns.
            - Call out any syntax, library, typing, or runtime differences that matter.
            """
        ).strip()

    return dedent(
        f"""
        Product context: Smart Code Helper, June 2025 release.
        Task: {task}
        Language: {language}

        Task details:
        {task_block}

        Developer question:
        {question_block}

        {conversion_block}

        Response expectations:
        - Start with a short summary.
        - Use clear sections when helpful.
        - Include code blocks for fixes, refactors, tests, or translations.
        - Mention edge cases or tradeoffs when relevant.

        Code:
        ```{language.lower()}
        {code}
        ```
        """
    ).strip()


class CodeAssistantClient:
    def __init__(self, *, model: str, temperature: float) -> None:
        self.client = OpenAI()
        self.model = model
        self.temperature = temperature

    def run(self, prompt: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            temperature=self.temperature,
            instructions=SYSTEM_PROMPT,
            input=prompt,
        )
        return response.output_text
