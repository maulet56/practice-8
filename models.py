from config import BASE_RATE


class Policy:
    """Сақтандыру полисі класы (holder, age, coverage)."""

    def __init__(self, holder: str, age: int, coverage: float):
        if not holder or not str(holder).strip():
            raise ValueError("Сақтандырылушының аты-жөні (holder) бос болмауы керек!")
        self._holder = holder.strip()
        self._age = age
        self._coverage = coverage

    @property
    def holder(self) -> str:
        return self._holder

    @property
    def age(self) -> int:
        return self._age

    @property
    def coverage(self) -> float:
        return self._coverage

    def premium(self) -> float:
        """Жасқа қарай сақтандыру жарнасын есептейді."""
        if self._age < 25:
            age_coef = 1.5
        elif self._age <= 50:
            age_coef = 1.0
        else:
            age_coef = 1.3
        return round(self._coverage * (BASE_RATE / 100) * age_coef, 2)

    def __str__(self) -> str:
        return f"Полис: {self._holder}, жасы: {self._age}, сомасы: {self._coverage:,.0f} ₸"

