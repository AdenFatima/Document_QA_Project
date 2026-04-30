import customtkinter as ctk
from tkinter import filedialog
import threading

# Import our custom modules
import pdf_processor
import ai_engine

class DocumentQA_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Document QA System")
        self.root.geometry("800x600")
        
        # Set a muted, modern dark theme (not too bright, not generic)
        ctk.set_appearance_mode("Dark")  
        ctk.set_default_color_theme("blue")

        self.selected_file_path = None
        self.extracted_text = None

        self.setup_ui()

    def setup_ui(self):
        # Header
        self.header_label = ctk.CTkLabel(self.root, text="Document Question Answering System", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.pack(pady=(20, 10))

        # File Selection Frame
        self.file_frame = ctk.CTkFrame(self.root)
        self.file_frame.pack(pady=10, padx=20, fill="x")

        self.select_btn = ctk.CTkButton(self.file_frame, text="Select PDF Document", command=self.select_file)
        self.select_btn.pack(side="left", padx=10, pady=10)

        self.file_label = ctk.CTkLabel(self.file_frame, text="No file selected", text_color="gray")
        self.file_label.pack(side="left", padx=10)

        # Question Input
        self.question_entry = ctk.CTkEntry(self.root, placeholder_text="Ask a question about the document...", height=40)
        self.question_entry.pack(pady=10, padx=20, fill="x")

        # Ask Button
        self.ask_btn = ctk.CTkButton(self.root, text="Ask Question", command=self.start_processing, height=40)
        self.ask_btn.pack(pady=10)

        # Status Label
        self.status_label = ctk.CTkLabel(self.root, text="Ready", text_color="gray")
        self.status_label.pack(pady=5)

        # Answer Text Box (Scrollable)
        self.answer_box = ctk.CTkTextbox(self.root, height=250, wrap="word", font=ctk.CTkFont(size=14))
        self.answer_box.pack(pady=(10, 20), padx=20, fill="both", expand=True)
        self.answer_box.insert("0.0", "Your answer will appear here...\n")
        self.answer_box.configure(state="disabled") # Make it read-only by default

    def select_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            self.selected_file_path = file_path
            # Just show the file name, not the whole long path
            self.file_label.configure(text=file_path.split("/")[-1], text_color="white")
            
            # Reset extracted text so we know to process the new file
            self.extracted_text = None 
            self.status_label.configure(text="File loaded. Waiting for question...")

    def start_processing(self):
        question = self.question_entry.get().strip()
        
        if not self.selected_file_path:
            self.update_answer("Error: Please select a PDF file first.")
            return
        if not question:
            self.update_answer("Error: Please type a question.")
            return

        # Update UI to show processing state
        self.ask_btn.configure(state="disabled")
        self.status_label.configure(text="Processing Document and Asking AI...", text_color="orange")
        self.update_answer("Thinking...")

        # Start background thread to prevent UI freezing
        thread = threading.Thread(target=self.process_question_thread, args=(question,))
        thread.start()

    def process_question_thread(self, question):
        # Step 1: Extract text (if we haven't already for this file)
        if self.extracted_text is None:
            self.extracted_text = pdf_processor.extract_text_from_pdf(self.selected_file_path)

        if self.extracted_text is None:
            self.root.after(0, self.finish_processing, "Error: Could not read the PDF.")
            return

        # Step 2: Ask the AI
        answer = ai_engine.ask_ai_question(self.extracted_text, question, self.selected_file_path)

        # Step 3: Send answer back to the main GUI thread safely
        self.root.after(0, self.finish_processing, answer)

    def finish_processing(self, answer):
        # Re-enable the button and update status
        self.ask_btn.configure(state="normal")
        self.status_label.configure(text="Done!", text_color="green")
        self.update_answer(answer)

    def update_answer(self, text):
        # Unlock the text box, write the answer, lock it again
        self.answer_box.configure(state="normal")
        self.answer_box.delete("0.0", "end")
        self.answer_box.insert("0.0", text)
        self.answer_box.configure(state="disabled")