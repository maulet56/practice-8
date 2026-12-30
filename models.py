class Policy:
    """Сақтандыру полисі класы."""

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

    def __str__(self) -> str:
        return f"Полис: {self._holder}, жасы: {self._age}, сомасы: {self._coverage:,.0f} ₸"
