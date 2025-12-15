import tkinter as tk
from frames import (
    LoginFrame, SignUpFrame, DashboardFrame, LogMoodFrame,
    MoodHistoryFrame, ViewMoodFrame, UpdateMoodFrame,
    QuoteLibraryFrame, HotlinesFrame, AboutFrame
)
from database import init_database
from config import BACKGROUND_LIGHT

class SafeSpaceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SafeSpace")
        
        # Full screen setup
        self.root.state('zoomed')  # maximize window
        self.root.attributes('-fullscreen', True)  # true fullscreen
        self.root.bind("<Escape>", lambda e: self.root.attributes('-fullscreen', False))  # ESC to exit fullscreen
        
        # Also keep the fixed size as fallback
        self.root.geometry("1100x650")
        self.root.resizable(False, False)
        self.root.configure(bg=BACKGROUND_LIGHT)

        self.container = tk.Frame(root, bg=BACKGROUND_LIGHT)
        self.container.pack(fill="both", expand=True)

        self.current_user = None
        self.current_email = None
        
        # Initialize database
        init_database()
        
        # Start with login view
        self.show_login()

    def clear_container(self):
        for w in self.container.winfo_children():
            w.destroy()

    # ---- Navigation methods ----
    def show_login(self):
        self.clear_container()
        # Optionally disable fullscreen for login
        self.root.attributes('-fullscreen', False)
        self.root.state('normal')
        LoginFrame(self.container, self)

    def show_dashboard(self, user_name, user_email):
        self.current_user = user_name
        self.current_email = user_email
        self.clear_container()
        # Enable fullscreen for dashboard
        self.root.attributes('-fullscreen', True)
        self.root.state('zoomed')
        DashboardFrame(self.container, self, user_name)
    def show_signup(self):
        self.clear_container()
        SignUpFrame(self.container, self)

    def show_dashboard(self, user_name, user_email):
        self.current_user = user_name
        self.current_email = user_email
        self.clear_container()
        # Enable fullscreen for dashboard
        self.root.attributes('-fullscreen', True)
        self.root.state('zoomed')
        DashboardFrame(self.container, self, user_name)

    def show_log_mood(self):
        self.clear_container()
        LogMoodFrame(self.container, self)

    def show_mood_history(self):
        self.clear_container()
        MoodHistoryFrame(self.container, self)

    def show_view_mood(self, mood_id):
        self.clear_container()
        ViewMoodFrame(self.container, self, mood_id)

    def show_update_mood(self, mood_id):
        self.clear_container()
        UpdateMoodFrame(self.container, self, mood_id)

    def show_quote_library(self):
        self.clear_container()
        QuoteLibraryFrame(self.container, self)

    def show_hotlines(self):
        self.clear_container()
        HotlinesFrame(self.container, self)
    
    def show_about(self):
        self.clear_container()
        AboutFrame(self.container, self)

# ----------------------------
# Run the app
# ----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = SafeSpaceApp(root)
    root.mainloop()