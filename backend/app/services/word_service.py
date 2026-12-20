from ..schemas.word import WordResponse


class WordService:
    @staticmethod
    def get_today_word() -> WordResponse:
        return WordResponse(
            word="persistent",
            phonetic="/pərˈsɪstənt/",
            meaning="Continuing firmly despite difficulty.",
            example="She was persistent in improving her English.",
            category="General",
            difficulty="B2",
        )