SUMMARY_PROMPT = """
Buat ringkasan materi berikut:

{text}
"""

QA_PROMPT = """
Jawab pertanyaan berdasarkan materi berikut.

Materi:
{text}

Pertanyaan:
{question}
"""

QUIZ_PROMPT = """
Buatkan 5 soal pilihan ganda dari materi berikut.

{text}
"""

RECOMMEND_PROMPT = """
Berikan rekomendasi topik yang perlu dipelajari berdasarkan materi berikut.

{text}
"""