# Document Question Answering System

A Python-based desktop application that allows users to upload PDF documents and ask questions about their content. The system utilizes Google's Gemini 2.5 Flash model for intelligent context retrieval and features built-in OCR capabilities for image-based/scanned PDFs.

## Features
* **Intelligent QA:** Answers questions based *strictly* on the provided document context to prevent AI hallucinations.
* **Smart OCR Fallback:** Automatically detects if a PDF is image-based and routes the file through Gemini's native vision capabilities for processing.
* **Modern GUI:** Built with `customtkinter` for a sleek, responsive, threaded dark-mode interface that doesn't freeze during AI processing.
* **Modular Design:** Clean separation of concerns (UI, PDF processing, AI Engine).

## Tech Stack
* **Language:** Python 3.x
* **UI Framework:** CustomTkinter
* **PDF Processing:** PyMuPDF (`fitz`)
* **AI Model:** Google Gemini 2.5 Flash (`google-genai`)

## Project Structure
```text
Document_QA_Project/
├── test_documents/      # Directory for sample PDFs
├── ai_engine.py         # Handles Gemini API connections and prompt generation
├── gui.py               # CustomTkinter interface and background threading
├── main.py              # Application entry point
├── pdf_processor.py     # PyMuPDF text extraction and OCR flagging
├── requirements.txt     # Project dependencies
├── .env.example         # Template for API credentials
└── README.md            # Project documentation