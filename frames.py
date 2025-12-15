import tkinter as tk
from tkinter import messagebox
from ui_components import RoundedButton, TwoColumnLayout
from database import (
    create_account, authenticate_user, save_mood, get_all_moods_with_ids,
    get_mood_by_id, update_mood, delete_mood
)
from config import (
    BACKGROUND_LIGHT, CARD_WHITE, TEXT_DARK, TEXT_SUB,
    BUTTON_BLUE, ENTRY_BG, PANEL_GRAY, BORDER_GRAY
)

# ----------------------------
# Login Frame 
# ----------------------------
class LoginFrame(TwoColumnLayout):
    def __init__(self, parent, app):
        super().__init__(parent, app,
                         left_title="SafeSpace",
                         left_subtitle="A GENTLE PLACE FOR YOUR TOUGHER DAYS",
                         right_title="Log In")

        form_frame = tk.Frame(self.right_center, bg=CARD_WHITE)
        form_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Email field with label
        email_label = tk.Label(form_frame, text="Email Address:", 
                               bg=CARD_WHITE, fg=TEXT_DARK, 
                               font=("Segoe UI", 11), anchor="w")
        email_label.pack(fill="x", pady=(0, 5))
        
        self.email_entry = tk.Entry(form_frame, font=("Segoe UI", 12),
                                    bg=ENTRY_BG, fg=TEXT_DARK, 
                                    insertbackground=TEXT_DARK, 
                                    bd=1, relief="solid")
        self.email_entry.pack(ipady=10, pady=(0, 15), fill="x")
        
        # Password field with label
        password_label = tk.Label(form_frame, text="Password:", 
                                  bg=CARD_WHITE, fg=TEXT_DARK, 
                                  font=("Segoe UI", 11), anchor="w")
        password_label.pack(fill="x", pady=(0, 5))
        
        self.password_entry = tk.Entry(form_frame, font=("Segoe UI", 12),
                                       show="*", bg=ENTRY_BG, fg=TEXT_DARK, 
                                       insertbackground=TEXT_DARK, 
                                       bd=1, relief="solid")
        self.password_entry.pack(ipady=10, pady=(0, 20), fill="x")

        # Login button
        RoundedButton(form_frame, width=260, height=50, cornerradius=25,
                      fg=BUTTON_BLUE, text="Log In", 
                      command=self.attempt_login, 
                      text_color="#FFFFFF").pack(pady=(0, 20))

        # Sign up link
        signup_lbl = tk.Label(form_frame, 
                              text="Create an account", 
                              fg=BUTTON_BLUE, bg=CARD_WHITE,
                              cursor="hand2", font=("Segoe UI", 11))
        signup_lbl.pack()
        signup_lbl.bind("<Button-1>", lambda e: app.show_signup())

    def attempt_login(self):
        # Keep this method unchanged
        email = self.email_entry.get().strip()
        pw = self.password_entry.get().strip()
        if not email or not pw:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
        
        user_name = authenticate_user(email, pw)
        if user_name:
            self.app.show_dashboard(user_name, email)
        else:
            messagebox.showerror("Login Failed", "Incorrect email or password.")
# ----------------------------
# Sign Up Frame
# ----------------------------
class SignUpFrame(TwoColumnLayout):
    def __init__(self, parent, app):
        super().__init__(parent, app,
                         left_title="SafeSpace",
                         left_subtitle="A GENTLE PLACE FOR YOUR TOUGHER DAYS",
                         right_title="Sign Up")

        # Create a frame to hold all form elements
        form_frame = tk.Frame(self.right_center, bg=CARD_WHITE)
        form_frame.pack(fill="x", expand=True)

        # Name field with label
        name_label = tk.Label(form_frame, text="Full Name:", 
                              bg=CARD_WHITE, fg=TEXT_DARK, 
                              font=("Segoe UI", 11), anchor="w")
        name_label.pack(fill="x", pady=(0, 5))
        
        self.name_entry = tk.Entry(form_frame, font=("Segoe UI", 12),
                                   bg=ENTRY_BG, fg=TEXT_DARK, 
                                   insertbackground=TEXT_DARK, 
                                   bd=1, relief="solid")
        self.name_entry.pack(ipady=10, pady=(0, 15), fill="x")
        
        # Email field with label
        email_label = tk.Label(form_frame, text="Email Address:", 
                               bg=CARD_WHITE, fg=TEXT_DARK, 
                               font=("Segoe UI", 11), anchor="w")
        email_label.pack(fill="x", pady=(0, 5))
        
        self.email_entry = tk.Entry(form_frame, font=("Segoe UI", 12),
                                    bg=ENTRY_BG, fg=TEXT_DARK, 
                                    insertbackground=TEXT_DARK, 
                                    bd=1, relief="solid")
        self.email_entry.pack(ipady=10, pady=(0, 15), fill="x")
        
        # Password field with label
        password_label = tk.Label(form_frame, text="Password:", 
                                  bg=CARD_WHITE, fg=TEXT_DARK, 
                                  font=("Segoe UI", 11), anchor="w")
        password_label.pack(fill="x", pady=(0, 5))
        
        self.password_entry = tk.Entry(form_frame, font=("Segoe UI", 12),
                                       show="*", bg=ENTRY_BG, fg=TEXT_DARK, 
                                       insertbackground=TEXT_DARK, 
                                       bd=1, relief="solid")
        self.password_entry.pack(ipady=10, pady=(0, 20), fill="x")

        # Sign up button
        RoundedButton(form_frame, width=260, height=50, cornerradius=25,
                      fg=BUTTON_BLUE, text="Sign Up", 
                      command=self.register_account, 
                      text_color="#FFFFFF").pack(pady=(0, 20))

        # Login link
        login_lbl = tk.Label(form_frame, 
                             text="Already have an account? Log in", 
                             fg=BUTTON_BLUE, bg=CARD_WHITE, 
                             cursor="hand2", font=("Segoe UI", 11))
        login_lbl.pack()
        login_lbl.bind("<Button-1>", lambda e: app.show_login())

    def register_account(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        pw = self.password_entry.get().strip()
        if not name or not email or not pw:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
        
        if create_account(email, name, pw):
            messagebox.showinfo("Success", "Account created successfully!")
            self.app.show_login()

# ----------------------------
# Dashboard Frame
# ----------------------------
class DashboardFrame(tk.Frame):
    def __init__(self, parent, app, user_name):
        super().__init__(parent, bg=BACKGROUND_LIGHT)
        self.pack(fill="both", expand=True)
        self.app = app

        # Top bar
        topbar = tk.Frame(self, bg=CARD_WHITE)
        topbar.pack(fill="x", padx=30, pady=18)
        tk.Label(topbar, text="SafeSpace", fg=BUTTON_BLUE, bg=CARD_WHITE,
                 font=("Segoe UI", 20, "bold")).pack(side="left")
        nav_frame = tk.Frame(topbar, bg=CARD_WHITE)
        nav_frame.pack(side="right")
        RoundedButton(nav_frame, width=120, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="ABOUT", command=lambda: self.app.show_about(), text_color="#FFFFFF").pack(side="right", padx=(10,0))
        RoundedButton(nav_frame, width=120, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="LOG OUT", command=lambda: self.app.show_login(), text_color="#FFFFFF").pack(side="right")

        # Header
        tk.Label(self, text=f"Hello, {user_name}!", fg=TEXT_DARK, bg=BACKGROUND_LIGHT,
                 font=("Segoe UI", 36, "bold")).pack(pady=(10,4))
        tk.Label(self, text="Welcome back! Your feelings matter — let's heal, one day at a time.",
                 fg=TEXT_SUB, bg=BACKGROUND_LIGHT, font=("Segoe UI", 12, "italic")).pack(pady=(0,12))

        # Cards
        card_info = [
            ("😊", "Keep track of your mood", "Log Mood", lambda: self.app.show_log_mood()),
            ("📊", "View your past moods", "Mood History", lambda: self.app.show_mood_history()),
            ("📖", "Browse motivational quotes", "Quote Library", lambda: self.app.show_quote_library()),
            ("📞", "Get immediate emotional support", "Hotlines", lambda: self.app.show_hotlines())
        ]
        cards_frame = tk.Frame(self, bg=BACKGROUND_LIGHT)
        cards_frame.pack(pady=20)
        for idx, (emoji, desc, btn_text, cmd) in enumerate(card_info):
            r = idx // 2
            c = idx % 2
            card = tk.Frame(cards_frame, bg=CARD_WHITE, width=280, height=240,
                            bd=0, highlightthickness=1, highlightbackground=BORDER_GRAY)
            card.grid(row=r, column=c, padx=24, pady=18)
            card.pack_propagate(False)
            tk.Label(card, text=emoji, font=("Segoe UI", 36), bg=CARD_WHITE).pack(pady=(18,8))
            tk.Label(card, text=desc, fg=TEXT_DARK, bg=CARD_WHITE,
                     font=("Segoe UI", 14, "bold"), wraplength=240, justify="center").pack(pady=(0,12))
            RoundedButton(card, width=180, height=44, cornerradius=22,
                          fg=BUTTON_BLUE, text=btn_text, command=cmd, text_color="#FFFFFF").pack(pady=(6,12))

# ----------------------------
# Log Mood Frame
# ----------------------------
class LogMoodFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="Log Mood", bg=CARD_WHITE, fg=TEXT_DARK, font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to Dashboard", command=lambda: self.app.show_dashboard(self.app.current_user, self.app.current_email), text_color="#FFFFFF").pack(side="right", padx=18)

        tk.Label(self, text=f"How are you feeling today?", bg=CARD_WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 16, "bold")).pack(pady=(8, 6))

        moods = ["Happy", "Sad", "Angry", "Stress", "Anxious"]
        self.selected_mood = tk.StringVar(value="")

        mood_frame = tk.Frame(self, bg=CARD_WHITE)
        mood_frame.pack(pady=(0,8))

        for mood in moods:
            RoundedButton(mood_frame, width=90, height=36, cornerradius=18,
                          fg=BUTTON_BLUE, text=mood,
                          command=lambda m=mood: self.select_mood(m), text_color="#FFFFFF").pack(side="left", padx=6)

        self.mood_lbl = tk.Label(self, text="", bg=CARD_WHITE, fg=BUTTON_BLUE, font=("Segoe UI", 12, "bold"))
        self.mood_lbl.pack(pady=(0,6))

        self.text = tk.Text(self, height=12, width=80, bg=ENTRY_BG, fg=TEXT_DARK, bd=1, relief="solid",
                       wrap="word", insertbackground=TEXT_DARK)
        self.text.pack(padx=16, pady=(6,12))

        RoundedButton(self, width=160, height=40, cornerradius=20, fg=BUTTON_BLUE,
                      text="Submit Mood", command=self.save_action, text_color="#FFFFFF").pack(pady=(6,14))

    def select_mood(self, mood_name):
        self.selected_mood.set(mood_name)
        self.mood_lbl.config(text=f"Selected Mood: {mood_name}")

    def save_action(self):
        content = self.text.get("1.0", "end").strip()
        mood = self.selected_mood.get()
        if not mood:
            messagebox.showwarning("Select Mood", "Please select a mood before saving.", parent=self)
            return
        if not content:
            messagebox.showwarning("Empty", "Please write something before saving.", parent=self)
            return
        
        if save_mood(self.app.current_email, mood, content):
            messagebox.showinfo("Saved", f"Your '{mood}' mood has been saved.", parent=self)
            # Clear the form for another entry
            self.selected_mood.set("")
            self.mood_lbl.config(text="")
            self.text.delete("1.0", "end")

# ----------------------------
# Mood History Frame
# ----------------------------
class MoodHistoryFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="Mood History", bg=CARD_WHITE, fg=TEXT_DARK, font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to Dashboard", command=lambda: self.app.show_dashboard(self.app.current_user, self.app.current_email), text_color="#FFFFFF").pack(side="right", padx=18)

        moods_data = get_all_moods_with_ids(self.app.current_email)
        
        if not moods_data:
            tk.Label(self, text="No moods saved yet.", bg=CARD_WHITE, fg=TEXT_SUB,
                     font=("Segoe UI", 12)).pack(pady=20)
            return

        container = tk.Frame(self, bg=CARD_WHITE)
        container.pack(fill="both", expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, bg=CARD_WHITE, highlightthickness=0, height=420)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=CARD_WHITE)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0,0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Headers
        headers = ["Date", "Mood", "Notes", "Actions"]
        for col, h in enumerate(headers):
            tk.Label(scrollable_frame, text=h, bg=CARD_WHITE, fg=TEXT_DARK,
                     font=("Segoe UI", 12, "bold"), borderwidth=1, relief="solid",
                     width=20 if col !=2 else 40, height=2).grid(row=0, column=col, sticky="nsew")
        for col in range(4):
            scrollable_frame.grid_columnconfigure(col, weight=1)

        for row_idx, m in enumerate(moods_data, start=1):
            bg_color = PANEL_GRAY if row_idx%2==0 else CARD_WHITE

            tk.Label(scrollable_frame, text=m['timestamp'], bg=bg_color, fg=TEXT_SUB,
                     font=("Segoe UI", 10), borderwidth=1, relief="solid",
                     width=20, height=2).grid(row=row_idx, column=0, sticky="nsew")
            tk.Label(scrollable_frame, text=m['mood'], bg=bg_color, fg=TEXT_DARK,
                     font=("Segoe UI", 10), borderwidth=1, relief="solid",
                     width=20, height=2).grid(row=row_idx, column=1, sticky="nsew")
            notes_preview = (m['notes'][:50] + "...") if len(m['notes']) > 50 else m['notes']
            tk.Label(scrollable_frame, text=notes_preview, bg=bg_color, fg=TEXT_SUB,
                     font=("Segoe UI", 10), borderwidth=1, relief="solid",
                     width=40, height=2, anchor="w", justify="left").grid(row=row_idx, column=2, sticky="nsew")

            action_frame = tk.Frame(scrollable_frame, bg=bg_color)
            action_frame.grid(row=row_idx, column=3, sticky="nsew")
            action_frame.grid_columnconfigure((0,1,2), weight=1)

            RoundedButton(action_frame, width=60, height=28, cornerradius=14,
                          fg=BUTTON_BLUE, text="View", text_color="#FFFFFF",
                          command=lambda m_id=m['id']: self.app.show_view_mood(m_id)).grid(row=0, column=0, padx=2, pady=2)
            RoundedButton(action_frame, width=60, height=28, cornerradius=14,
                          fg=BUTTON_BLUE, text="Update", text_color="#FFFFFF",
                          command=lambda m_id=m['id']: self.app.show_update_mood(m_id)).grid(row=0, column=1, padx=2, pady=2)
            RoundedButton(action_frame, width=60, height=28, cornerradius=14,
                          fg="#FF4B4B", text="Delete", text_color="#FFFFFF",
                          command=lambda m_id=m['id']: self._delete_mood(m_id)).grid(row=0, column=2, padx=2, pady=2)

    def _delete_mood(self, mood_id):
        confirm = messagebox.askyesno("Delete Mood", "Are you sure you want to delete this mood entry?", parent=self)
        if confirm:
            if delete_mood(mood_id):
                messagebox.showinfo("Deleted", "Mood entry deleted.", parent=self)
                # refresh this frame
                self.app.show_mood_history()

# ----------------------------
# View Mood Frame
# ----------------------------
class ViewMoodFrame(tk.Frame):
    def __init__(self, parent, app, mood_id):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app
        
        # Get mood data from database
        mood = get_mood_by_id(mood_id)
        if not mood:
            messagebox.showerror("Error", "Mood entry not found.")
            self.app.show_mood_history()
            return

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text=f"View Mood - {mood['mood']}", bg=CARD_WHITE, fg=TEXT_DARK, font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to History", command=lambda: self.app.show_mood_history(), text_color="#FFFFFF").pack(side="right", padx=18)

        tk.Label(self, text=f"Mood: {mood['mood']}", bg=CARD_WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 14, "bold")).pack(pady=(8,6))
        tk.Label(self, text=f"Date: {mood['timestamp']}", bg=CARD_WHITE, fg=TEXT_SUB,
                 font=("Segoe UI", 11)).pack(pady=(0,8))
        text = tk.Text(self, height=12, width=100, bg=ENTRY_BG, fg=TEXT_DARK,
                       bd=1, relief="solid", wrap="word")
        text.pack(padx=16, pady=(0,12))
        text.insert("1.0", mood['notes'])
        text.config(state="disabled")

# ----------------------------
# Update Mood Frame
# ----------------------------
class UpdateMoodFrame(tk.Frame):
    def __init__(self, parent, app, mood_id):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app
        self.mood_id = mood_id
        
        # Get mood data from database
        mood_data = get_mood_by_id(mood_id)
        if not mood_data:
            messagebox.showerror("Error", "Mood entry not found.")
            self.app.show_mood_history()
            return

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="Update Mood", bg=CARD_WHITE, fg=TEXT_DARK, font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to History", command=lambda: self.app.show_mood_history(), text_color="#FFFFFF").pack(side="right", padx=18)

        tk.Label(self, text="Update your mood entry", bg=CARD_WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 16, "bold")).pack(pady=(8, 6))

        moods = ["Happy", "Sad", "Angry", "Stress", "Anxious"]
        self.selected_mood = tk.StringVar(value=mood_data['mood'])

        mood_frame = tk.Frame(self, bg=CARD_WHITE)
        mood_frame.pack(pady=(0,8))

        # Selected mood label
        self.mood_lbl = tk.Label(self, text=f"Selected Mood: {self.selected_mood.get()}",
                                 bg=CARD_WHITE, fg=BUTTON_BLUE, font=("Segoe UI", 12, "bold"))
        self.mood_lbl.pack(pady=(6,6))

        # Create mood buttons
        for mood in moods:
            def select_mood(m=mood):
                self.selected_mood.set(m)
                self.mood_lbl.config(text=f"Selected Mood: {m}")

            btn = RoundedButton(mood_frame, width=90, height=36, cornerradius=18,
                          fg=BUTTON_BLUE, text=mood,
                          command=select_mood, text_color="#FFFFFF")
            btn.pack(side="left", padx=6)

        self.text = tk.Text(self, height=12, width=80, bg=ENTRY_BG, fg=TEXT_DARK, bd=1, relief="solid", wrap="word")
        self.text.pack(padx=16, pady=(6,12))
        self.text.insert("1.0", mood_data['notes'])

        RoundedButton(self, width=160, height=44, cornerradius=22,
                      fg=BUTTON_BLUE, text="Submit", command=self.submit_action, text_color="#FFFFFF").pack(pady=12)

    def submit_action(self):
        mood = self.selected_mood.get()
        content = self.text.get("1.0", "end").strip()
        if not mood:
            messagebox.showwarning("Select Mood", "Please select a mood.", parent=self)
            return
        if not content:
            messagebox.showwarning("Empty", "Please enter your notes.", parent=self)
            return
        
        if update_mood(self.mood_id, mood, content):
            messagebox.showinfo("Updated", "Mood updated successfully.", parent=self)
            self.app.show_mood_history()

# ----------------------------
# Quote Library Frame
# ----------------------------
class QuoteLibraryFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="Motivational Quotes", bg=CARD_WHITE, fg=TEXT_DARK, font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to Dashboard", command=lambda: self.app.show_dashboard(self.app.current_user, self.app.current_email), text_color="#FFFFFF").pack(side="right", padx=18)

        quotes = [
            "Keep going, you're doing great!",
            "Every day is a fresh start.",
            "You are stronger than you think.",
            "Small steps forward are still progress.",
            "Be kind to yourself — healing takes time.",
            "Believe in yourself, even on the hard days.",
            "Progress is progress, no matter how small.",
            "You don't have to have it all figured out today.",
            "Take a deep breath — you're learning and growing.",
            "It's okay to rest; you're not giving up.",
            "Your efforts matter more than you realize.",
            "One step at a time is more than enough.",
            "You are allowed to move at your own pace.",
            "Even slow growth is still growth.",
            "You've survived every tough day so far.",
            "Trust the process, even when it feels unclear.",
            "You're doing the best you can right now.",
            "Setbacks don't erase your progress.",
            "You deserve patience, especially from yourself.",
            "Keep showing up — that's courage.",
            "Better days are quietly on their way."
        ]
        body = tk.Frame(self, bg=CARD_WHITE)
        body.pack(pady=12, padx=18)
        for q in quotes:
            tk.Label(body, text=f"'{q}'", bg=CARD_WHITE, fg=TEXT_SUB, font=("Segoe UI", 12), wraplength=900, justify="center").pack(padx=18, pady=8)

# ----------------------------
# Hotlines Frame
# ----------------------------
class HotlinesFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=CARD_WHITE)
        self.pack(fill="both", expand=True)
        self.app = app

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="Hotlines", bg=CARD_WHITE, fg=TEXT_DARK, 
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to Dashboard", 
                      command=lambda: self.app.show_dashboard(self.app.current_user, self.app.current_email), 
                      text_color="#FFFFFF").pack(side="right", padx=18)

        main_container = tk.Frame(self, bg=CARD_WHITE)
        main_container.pack(fill="both", expand=True)
        center_wrapper = tk.Frame(main_container, bg=CARD_WHITE)
        center_wrapper.pack(expand=True, fill="both")
        content_frame = tk.Frame(center_wrapper, bg=CARD_WHITE)
        content_frame.pack(expand=True)

        tk.Label(content_frame, text="Emergency & Support Hotlines", bg=CARD_WHITE, 
                 fg=TEXT_DARK, font=("Segoe UI", 24, "bold")).pack(pady=(0, 20))

        hotlines = [
            ("Philippine National Emergency Hotline", "911"),
            ("National Mental Health Hotline (DOH)", "1553"),
            ("National Center for Mental Health (NCMH)", "0917-899-8727 | 989-8727"),
            ("Philippine Red Cross", "143 | 8527-0000"),
            ("Philippine National Police (PNP) Hotline", "117"),
            ("Philippine Coast Guard", "0917-PCG-DOTC (0917-724-3682)"),
            ("National Disaster Risk Reduction and Management Council (NDRRMC)", "8911-1406 | 8911-2665 | 8911-5061 TO 65"),
            ("Department of Health (DOH) Hotline", "8711-1001 to 02"), 
            ("Bureau of Fire Protection (BFP)", "117 | 3410-6319"),
            ("Philippine Volcanic and Seismic Center (PHIVOLCS)", "8927-1541 | 8926-4251"),
            ("Suicide Prevention Hotline (Hopeline)", "(02) 8804-4673 | 0917-558-4673"),
            ("Violence Against Women (VAW) Hotline", "(02) 8536-0446 | 0917-846-1347"),
            ("Child Protective Services", "(02) 8531-9000"),
            ("International Suicide Prevention", "Find your local helpline")
        ]
        
        hotlines_frame = tk.Frame(content_frame, bg=CARD_WHITE)
        hotlines_frame.pack(pady=10)
        
        for title, num in hotlines:
            row = tk.Frame(hotlines_frame, bg=CARD_WHITE)
            row.pack(fill="x", pady=8)
            title_label = tk.Label(row, text=title + ":", bg=CARD_WHITE, fg=TEXT_SUB, 
                                 font=("Segoe UI", 11), width=50, anchor="e")
            title_label.pack(side="left", padx=(0, 10))
            num_label = tk.Label(row, text=num, bg=CARD_WHITE, fg=BUTTON_BLUE, 
                               font=("Segoe UI", 11, "bold"), width=30, anchor="w")
            num_label.pack(side="left")
        
        note_frame = tk.Frame(content_frame, bg=CARD_WHITE)
        note_frame.pack(pady=(20, 10))
        tk.Label(note_frame, text="📞 All calls are confidential and free of charge", 
                 bg=CARD_WHITE, fg=TEXT_SUB, font=("Segoe UI", 10, "italic")).pack(pady=5)
        tk.Label(note_frame, text="⏰ Most hotlines operate 24/7", 
                 bg=CARD_WHITE, fg=TEXT_SUB, font=("Segoe UI", 10, "italic")).pack()

# ----------------------------
# About Frame
# ----------------------------
class AboutFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BACKGROUND_LIGHT)
        self.pack(fill="both", expand=True)
        self.app = app

        header = tk.Frame(self, bg=CARD_WHITE)
        header.pack(fill="x", pady=12)
        tk.Label(header, text="About SafeSpace", bg=CARD_WHITE, fg=TEXT_DARK, 
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=18)
        RoundedButton(header, width=160, height=36, cornerradius=18,
                      fg=BUTTON_BLUE, text="Back to Dashboard", 
                      command=lambda: self.app.show_dashboard(self.app.current_user, self.app.current_email), 
                      text_color="#FFFFFF").pack(side="right", padx=18)

        main_container = tk.Frame(self, bg=BACKGROUND_LIGHT)
        main_container.pack(fill="both", expand=True)
        canvas = tk.Canvas(main_container, bg=BACKGROUND_LIGHT, highlightthickness=0)
        scrollbar = tk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        centered_frame = tk.Frame(canvas, bg=BACKGROUND_LIGHT)
        
        def configure_scrollregion(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        centered_frame.bind("<Configure>", configure_scrollregion)
        
        canvas.create_window((canvas.winfo_reqwidth()//2, 0), window=centered_frame, anchor="n")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        def update_canvas_window(event):
            canvas.coords("all", event.width//2, 0)
            canvas.itemconfig("all", width=event.width)
        canvas.bind("<Configure>", update_canvas_window)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def _on_mouse_wheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mouse_wheel)
        
        # Content
        title_frame = tk.Frame(centered_frame, bg=BACKGROUND_LIGHT)
        title_frame.pack(pady=(20, 10))
        tk.Label(title_frame, text="🌿", bg=BACKGROUND_LIGHT, 
                 font=("Segoe UI", 48)).pack()
        tk.Label(centered_frame, text="SafeSpace", bg=BACKGROUND_LIGHT, fg=BUTTON_BLUE,
                 font=("Segoe UI", 32, "bold")).pack()
        tk.Label(centered_frame, text="A Gentle Place for Your Tougher Days", bg=BACKGROUND_LIGHT, fg=TEXT_SUB,
                 font=("Segoe UI", 14, "italic")).pack(pady=(0, 30))
        
        mission_container = tk.Frame(centered_frame, bg=CARD_WHITE, bd=1, relief="solid", 
                                     highlightbackground=BORDER_GRAY)
        mission_container.pack(pady=10, padx=20)
        tk.Label(mission_container, text="Our Mission", bg=CARD_WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 18, "bold")).pack(pady=(15, 10))
        mission_text = """To provide a safe, private, and compassionate digital space where individuals 
can openly express their emotions, track their mental well-being journey, 
and access resources for emotional support — because every feeling matters 
and no one should navigate tough days alone."""
        mission_text_frame = tk.Frame(mission_container, bg=CARD_WHITE)
        mission_text_frame.pack()
        tk.Label(mission_text_frame, text=mission_text, bg=CARD_WHITE, fg=TEXT_SUB,
                 font=("Segoe UI", 11), justify="center", wraplength=600).pack(pady=(0, 15), padx=20)
        
        tk.Label(centered_frame, text="What SafeSpace Offers", bg=BACKGROUND_LIGHT, fg=TEXT_DARK,
                 font=("Segoe UI", 24, "bold")).pack(pady=(30, 15))
        features = [
            ("📝 Mood Tracking", "Log and monitor your emotional journey over time"),
            ("📊 History Insights", "Review past moods to understand patterns and progress"),
            ("💭 Private Journal", "Express thoughts freely in your personal, secure space"),
            ("🌈 Motivational Quotes", "Access uplifting messages for encouragement"),
            ("📞 Emergency Resources", "Quick access to support hotlines when needed"),
            ("🔒 Complete Privacy", "Your data is secure and confidential")
        ]
        features_container = tk.Frame(centered_frame, bg=BACKGROUND_LIGHT)
        features_container.pack()
        for feature, description in features:
            feature_row = tk.Frame(features_container, bg=BACKGROUND_LIGHT)
            feature_row.pack(pady=5, anchor="center")
            tk.Label(feature_row, text=feature, bg=BACKGROUND_LIGHT, fg=BUTTON_BLUE,
                     font=("Segoe UI", 12, "bold")).pack(side="left", padx=(0, 10))
            tk.Label(feature_row, text=description, bg=BACKGROUND_LIGHT, fg=TEXT_SUB,
                     font=("Segoe UI", 11)).pack(side="left")
        
        tk.Label(centered_frame, text="Our Core Values", bg=BACKGROUND_LIGHT, fg=TEXT_DARK,
                 font=("Segoe UI", 24, "bold")).pack(pady=(30, 15))
        values = [
            ("🤝 Compassion", "We approach mental health with empathy and understanding"),
            ("🔐 Privacy", "Your emotional data belongs only to you"),
            ("📈 Progress", "We celebrate small steps in your wellness journey"),
            ("💪 Strength", "We believe in your resilience and capacity to heal"),
            ("🌱 Growth", "Mental well-being is an ongoing journey, not a destination")
        ]
        values_container = tk.Frame(centered_frame, bg=BACKGROUND_LIGHT)
        values_container.pack()
        for value, description in values:
            value_row = tk.Frame(values_container, bg=BACKGROUND_LIGHT)
            value_row.pack(pady=5, anchor="center")
            tk.Label(value_row, text=value, bg=BACKGROUND_LIGHT, fg=TEXT_DARK,
                     font=("Segoe UI", 12, "bold")).pack(side="left", padx=(0, 10))
            tk.Label(value_row, text=description, bg=BACKGROUND_LIGHT, fg=TEXT_SUB,
                     font=("Segoe UI", 11)).pack(side="left")
        
        footer_frame = tk.Frame(centered_frame, bg=BACKGROUND_LIGHT)
        footer_frame.pack(pady=(30, 20))
        tk.Label(footer_frame, text="💙 Remember: It's okay not to be okay. What matters is that you're here, taking steps toward feeling better.", 
                 bg=BACKGROUND_LIGHT, fg=TEXT_SUB, font=("Segoe UI", 11, "italic"), wraplength=600, justify="center").pack()
        tk.Label(footer_frame, text="Version 1.0 | Made with care", 
                 bg=BACKGROUND_LIGHT, fg=TEXT_SUB, font=("Segoe UI", 10)).pack(pady=(10, 0))