import customtkinter as ctk
from tkinter import filedialog
from pathlib import Path

COLORS = {
    "background": "#171B22",
    "sidebar": "#222A35",
    "surface": "#344153",
    "accent": "#F08A45",
    "accent_hover": "#D87332",
    "text": "#F4F5F7",
    "secondary_text": "#B0B7C2",
    "muted": "#777F8C",
    "border": "#414D5E",
}


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MaskMeApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window
        self.title("MaskMe")
        self.geometry("1000x650")
        self.minsize(800, 550)
        self.configure(fg_color=COLORS["background"])

        # Grid Configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=200,
            corner_radius=0,
            fg_color=COLORS["sidebar"]
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Main Content
        self.main_content = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=COLORS["background"]
        )
        self.main_content.grid(row=0, column=1, sticky="nsew")

        self.create_sidebar()
        self.show_page("Home")

    def create_sidebar(self):

        # Branding
        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="MaskMe",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=COLORS["text"]
        )
        self.logo.pack(pady=(35, 40))

        # Navigation Buttons
        self.nav_buttons = {}

        pages = ["Home", "Process", "History", "Settings"]

        for page in pages:

            button = ctk.CTkButton(
                self.sidebar,
                text=page,
                anchor="w",
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color=COLORS["surface"],
                text_color=COLORS["text"],
                command=lambda p=page: self.show_page(p)
            )

            button.pack(fill="x", padx=15, pady=5)
            self.nav_buttons[page] = button

        # Version Label
        self.version_label = ctk.CTkLabel(
            self.sidebar,
            text="MaskMe v1.0",
            font=ctk.CTkFont(size=12),
            text_color=COLORS["muted"]
        )
        self.version_label.pack(pady=20, side="bottom")

    def show_page(self, page_name):

        # Clear Previous Content
        for widget in self.main_content.winfo_children():
            widget.destroy()

        # Update Navigation Buttons
        for name, button in self.nav_buttons.items():

            if name == page_name:
                button.configure(
                    fg_color=COLORS["accent"],
                    hover_color=COLORS["accent_hover"],
                    text_color=COLORS["background"]
                )
            else:
                button.configure(
                    fg_color="transparent",
                    hover_color=COLORS["surface"],
                    text_color=COLORS["text"]
                )

        # Page Title
        title = ctk.CTkLabel(
            self.main_content,
            text=page_name,
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color=COLORS["text"]
        )
        title.pack(anchor="w", padx=35, pady=(35, 10))

        # Display Selected Page
        if page_name == "Home":
            self.show_home()

        elif page_name == "Process":
            self.show_process()

        elif page_name == "History":
            self.show_history()

        elif page_name == "Settings":
            self.show_settings()

    def show_home(self):

        home_label = ctk.CTkLabel(
            self.main_content,
            text="Welcome to MaskMe!",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=COLORS["text"]
        )
        home_label.pack(anchor="w", padx=35, pady=10)

        description = ctk.CTkLabel(
            self.main_content,
            text="Protect your privacy by anonymizing faces, license plates, and more.",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["secondary_text"],
            wraplength=600,
            justify="left"
        )
        description.pack(anchor="w", padx=35, pady=10)

    def show_process(self):
        self.selected_file = None

        container = ctk.CTkFrame(
            self.main_content,
            fg_color=COLORS["sidebar"],
            corner_radius=12
        )
        container.pack(fill="both", expand=False, padx=35, pady=20)

        heading = ctk.CTkLabel(
            container,
            text="Select a file to process",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=COLORS["text"]
        )
        heading.pack(anchor="w", padx=20, pady=(25, 10))

        self.file_label = ctk.CTkLabel(
            container,
            text="No file selected.",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["muted"]
        )
        self.file_label.pack(pady=15)

        browse_button = ctk.CTkButton(
            container,
            text="Browse Files",
            height=40,
            command=self.select_file,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            text_color=COLORS["background"]
        )
        browse_button.pack(pady=(10, 25))

        self.process_button = ctk.CTkButton(
            self.main_content,
            text="Start Processing",
            height=45,
            width=100,
            state="disabled",
            fg_color=COLORS["surface"],
            text_color=COLORS["muted"],
        )
        self.process_button.pack(anchor="w", padx=35, pady=10)

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Select an Image or Video File",
            filetypes=[("Image and Video Files", "*.jpg *.jpeg *.png *.bmp *.mp4 *.avi *.mov *.mkv")]
        )
        if not file_path:
            return

        self.selected_file = Path(file_path)
        extension = self.selected_file.suffix.lower()
        if extension in [".jpg", ".jpeg", ".png", ".bmp", ".webp"]:
            file_type = "Image"
        else:
            file_type = "Video"

        self.file_label.configure(
            text=f"Selected {file_type}: {self.selected_file.name}",
            text_color=COLORS["text"]
        )
        self.process_button.configure(
            state="normal",
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            text_color=COLORS["background"]
        )

    def show_history(self):

        label = ctk.CTkLabel(
            self.main_content,
            text="Your previous processing jobs will appear here.",
            text_color=COLORS["secondary_text"]
        )
        label.pack(anchor="w", padx=35, pady=20)

    def show_settings(self):

        label = ctk.CTkLabel(
            self.main_content,
            text="Application settings will appear here.",
            text_color=COLORS["secondary_text"]
        )
        label.pack(anchor="w", padx=35, pady=20)


if __name__ == "__main__":
    app = MaskMeApp()
    app.mainloop()