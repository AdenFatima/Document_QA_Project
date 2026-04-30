import customtkinter as ctk
from gui import DocumentQA_GUI

if __name__ == "__main__":
    # Create the main window instance
    root = ctk.CTk()
    
    # Launch our custom GUI inside that window
    app = DocumentQA_GUI(root)
    
    # Start the application loop (keeps the window open)
    root.mainloop()