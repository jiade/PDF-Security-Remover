import customtkinter as ctk
import pikepdf
import os
from tkinter import filedialog, messagebox
import threading
from tkinterdnd2 import DND_FILES, TkinterDnD

# Set the theme and color options
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# Create a class that inherits from both CTk and TkinterDnD.DnDWrapper
class Tk(ctk.CTk, TkinterDnD.DnDWrapper):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.TkdndVersion = TkinterDnD._require(self)

class PDFUnlockerApp(Tk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("PDF Security Remover")
        self.geometry("600x400")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Enable Drag and Drop
        self.drop_target_register(DND_FILES)
        self.dnd_bind('<<Drop>>', self.drop)

        # Variables
        self.selected_file_path = None

        # Main Frame
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Title Label
        self.title_label = ctk.CTkLabel(self.main_frame, text="PDF Security Remover", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Description Label
        self.desc_label = ctk.CTkLabel(self.main_frame, text="Select or Drag & Drop a PDF file to remove restrictions\nNote: The file must be openable without a password.", text_color="gray")
        self.desc_label.grid(row=1, column=0, padx=20, pady=(0, 20))

        # File Selection Button
        self.select_button = ctk.CTkButton(self.main_frame, text="Select PDF File", command=self.select_file, height=40)
        self.select_button.grid(row=2, column=0, padx=20, pady=10)

        # Selected File Path Label
        self.file_path_label = ctk.CTkLabel(self.main_frame, text="No file selected", text_color="gray", wraplength=500)
        self.file_path_label.grid(row=3, column=0, padx=20, pady=10)

        # Unlock Button (Initially Disabled)
        self.unlock_button = ctk.CTkButton(self.main_frame, text="Remove Security", command=self.start_unlock_thread, state="disabled", fg_color="transparent", border_width=2, height=40)
        self.unlock_button.grid(row=4, column=0, padx=20, pady=20)

        # Status Label
        self.status_label = ctk.CTkLabel(self.main_frame, text="", font=ctk.CTkFont(size=14))
        self.status_label.grid(row=5, column=0, padx=20, pady=10)

    def select_file(self):
        filename = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if filename:
            self.process_selected_file(filename)

    def drop(self, event):
        # event.data contains the file path (sometimes wrapped in {})
        data = event.data
        if data.startswith('{') and data.endswith('}'):
            data = data[1:-1]
        
        self.process_selected_file(data)

    def process_selected_file(self, filename):
        if filename and filename.lower().endswith('.pdf'):
            self.selected_file_path = filename
            self.file_path_label.configure(text=f"Selected: {os.path.basename(filename)}", text_color=("black", "white"))
            self.unlock_button.configure(state="normal", fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])
            self.status_label.configure(text="", text_color="gray")
        else:
            self.status_label.configure(text="Error: Please select a valid PDF file.", text_color="red")

    def start_unlock_thread(self):
        if not self.selected_file_path:
            return
        
        self.unlock_button.configure(state="disabled")
        self.select_button.configure(state="disabled")
        self.status_label.configure(text="Processing...", text_color="blue")
        
        thread = threading.Thread(target=self.remove_security)
        thread.start()

    def remove_security(self):
        try:
            input_path = self.selected_file_path
            base, ext = os.path.splitext(input_path)
            output_path = f"{base}_unlocked{ext}"

            with pikepdf.open(input_path) as pdf:
                pdf.save(output_path)
            
            self.after(0, lambda: self.unlock_success(output_path))
            
        except pikepdf.PasswordError:
             self.after(0, lambda: self.unlock_error("Error: This PDF requires a user password to open."))
        except Exception as e:
             self.after(0, lambda: self.unlock_error(f"Error: {str(e)}"))

    def unlock_success(self, output_path):
        self.status_label.configure(text=f"Success! Saved as:\n{os.path.basename(output_path)}", text_color="green")
        self.unlock_button.configure(state="normal")
        self.select_button.configure(state="normal")

    def unlock_error(self, message):
        self.status_label.configure(text=message, text_color="red")
        self.unlock_button.configure(state="normal")
        self.select_button.configure(state="normal")

if __name__ == "__main__":
    app = PDFUnlockerApp()
    app.mainloop()
