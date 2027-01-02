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
        self.geometry("1000x650")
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
                fg_color="transparent",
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
        for widget in self.main_content.winfo_children():
            widget.destroy()

        # Update Button Colors
        for name, button in self.nav_buttons.items():
            if name == page_name:
                button.configure(fg_color="#0a2a6e")
            else:
                button.configure(fg_color="transparent")

        # Page Title
        title = ctk.CTkLabel(self.main_content, text=page_name, font=ctk.CTkFont(size=30, weight="bold"), text_color="#ffffff")
        title.pack(anchor="w", padx=35, pady=(35, 10))

        # Main Content
        if page_name == "Home":
            self.show_home()
        elif page_name == "Process":
            self.show_process()
        elif page_name == "History":
            self.show_history()
        elif page_name == "Settings":
            self.show_settings()

    def show_home(self):
        home_label = ctk.CTkLabel(self.main_content, text="Welcome to MaskMe!", font=ctk.CTkFont(size=20), text_color="#ffffff")
        home_label.pack(anchor="w", padx=35, pady=10)

        description = ctk.CTkLabel(
            self.main_content,
            text="Protect your privacy by anonymizing faces, license plates, and more.",
            font=ctk.CTkFont(size=14),
            text_color="#cccccc",
            wraplength=500,
            justify="left"
        )
        description.pack(anchor="w", padx=35, pady=10)

    def show_process(self):
        label = ctk.CTkLabel(
            self.main_content,
            text="Processing interface coming soon.",
            text_color="#AAAAAA"
        )
        label.pack(anchor="w", padx=35, pady=20)

    def show_history(self):
        label = ctk.CTkLabel(
            self.main_content,
            text="Your previous processing jobs will appear here.",
            text_color="#AAAAAA"
        )
        label.pack(anchor="w", padx=35, pady=20)

    def show_settings(self):
        label = ctk.CTkLabel(
            self.main_content,
            text="Application settings will appear here.",
            text_color="#AAAAAA"
        )
        label.pack(anchor="w", padx=35, pady=20)



if __name__ == "__main__":
    app = MaskMeApp()
    app.mainloop()
