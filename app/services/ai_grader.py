import re

from google import genai


class AIModelUnavailableError(Exception):
    """Raised when the AI model is temporarily unavailable (HTTP 503)."""

class AIRateLimitError(Exception):
    """Raised when the AI service rate limit is exceeded (HTTP 429)."""


class AIGrader:
    def __init__(self, api_key: str | None, model_name: str = "gemini-3-flash-preview"):
        self.model_name = model_name
        self.client = genai.Client(api_key=api_key) if api_key else None

    @staticmethod
    def _fallback_score(ref_answer: str, user_answer: str) -> int:
        ref = str(ref_answer).strip().lower()
        user = str(user_answer).strip().lower()
        if user == ref:
            return 10
        try:
            if float(user) == float(ref):
                return 10
        except ValueError:
            pass
        return 0

    def score(self, question_text: str, ref_answer: str, user_answer: str) -> int:
        if self._fallback_score(ref_answer, user_answer) == 10:
            return 10

        if not self.client:
            return 0

        prompt = (
            "You are a strict grader. Grade the user's answer to the question against the reference answer.\n"
            "- Return only a single integer from 0 to 10 inclusive.\n"
            "- 0 means completely incorrect, 10 means fully correct.\n"
            f"Question: {question_text}\n"
            f"Reference answer: {ref_answer}\n"
            f"User answer: {user_answer}\n"
            "Score (0-10):"
        )

        try:
            response = self.client.models.generate_content(model=self.model_name, contents=prompt)
            raw = (response.text or "").strip()
            match = re.search(r"(-?\d+)", raw)
            score = int(match.group(1)) if match else self._fallback_score(ref_answer, user_answer)
        except Exception as error:
            msg = str(error) or ""
            status_code = getattr(error, "status_code", None) or getattr(error, "code", None)
            if status_code == 503:
                raise AIModelUnavailableError(msg)
            if status_code == 429:
                raise AIRateLimitError(msg)
            print(error)
            score = self._fallback_score(ref_answer, user_answer)

        return max(0, min(10, score))
