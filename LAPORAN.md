# Laporan Praktikum Agentic AI: LibFlow AI

Nama: ____    NIM: ____    Kelas: ____

> Susunan Praktikum 1–3 ini perkiraan dari isi repositori, bukan dari modul resmi.
> Sumber awal: https://github.com/kucingcoder/Agentic-AI/tree/main/libflow-ai

## Praktikum 1: Menjalankan dan memahami agen
1. Salin `.env.example` menjadi `.env`, isi `SUMOPOD_API_KEY`.
2. `uv venv`, lalu `uv pip install -e ".[dev]"`, lalu `uv run python -m app.main`.
3. Buka http://127.0.0.1:8000 dan coba: pinjam Clean Code, cari buku AI & ML, booking RM-B besok.

Alur agen (LangGraph): retrieve_policy → llm_reason ⇄ execute_tools → jawaban.

Tangkapan layar: (tempel di sini)

## Praktikum 2: Menambah tool `return_book`
Agen kini bisa menerima pengembalian buku. Tool tersedia di LangGraph dan server MCP.
- Stok bertambah satu kali walaupun perintah diulang (idempotent).
- Hanya pinjaman milik sendiri yang bisa dikembalikan lewat agen.
- Buku yang sudah dikembalikan bisa dipinjam lagi di hari yang sama.

Uji di chat: "Pinjam buku BK-001", lalu "Kembalikan pinjaman <kode LN>".

Tangkapan layar: (tempel di sini)

## Praktikum 3: Guardrail Human-in-the-Loop
Booking dengan peserta lebih dari 8 orang (`MAX_ATTENDEES_AUTO_ALLOW`) harus disetujui Pustakawan.

Uji di chat: "Booking RM-C besok 09.00–11.00 untuk 10 orang untuk workshop", lalu setujui di tab Kontrol.

Tangkapan layar: (tempel di sini)

## Hasil pengujian otomatis
`uv run pytest`: 14 tes lulus. Tes ini tidak memanggil model AI.

## Kesimpulan
(tulis dengan kata-kata sendiri)
