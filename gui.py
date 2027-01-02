import customtkinter as ctk

# Set general window appearance
ctk.set_appearance_mode("dark")  # Modes: "System" (default), "Dark", "Light"
ctk.set_default_color_theme("blue")

# App
class MaskMeApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window
        self.title("MaskMe")
        self.geometry("600x400")
        self.minsize(600, 400)

        # Grid configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=140, corner_radius=3, fg_color="#062562")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Main Content
        self.main_content = ctk.CTkFrame(self, corner_radius=0, fg_color="#07193d")
        self.main_content.grid(row=0, column=1, sticky="nsew")
        self.create_sidebar()
        self.show_page("Home")

    def create_sidebar(self):
        # Branding
        self.logo = ctk.CTkLabel(self.sidebar, text="MaskMe", font=ctk.CTkFont(size=26, weight="bold"), text_color="#ffffff")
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
                fg_color="#transparent",
                hover_color="#0a2a6e",
                command=lambda p=page: self.show_page(p)
            )
            button.pack(fill="x", padx=15, pady=5)
            self.nav_buttons[page] = button

        # Version Label
        self.version_label = ctk.CTkLabel(self.sidebar, text="MaskMe v1.0", font=ctk.CTkFont(size=12), text_color="#777777")
        self.version_label.pack(pady=20, side="bottom")

    def show_page(self, page_name):
        # Clear old content

    


if __name__ == "__main__":
    app = MaskMeApp()
    app.mainloop()
