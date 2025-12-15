import tkinter as tk
from config import BUTTON_BLUE

class RoundedButton(tk.Canvas):
    def __init__(self, parent, width, height, cornerradius, padding=2,
                 bg=None, fg=BUTTON_BLUE, text="", command=None, text_color="#FFFFFF"):
        try:
            parent_bg = parent.cget("bg")
        except Exception:
            parent_bg = None
        bg = parent_bg if bg is None else bg
        super().__init__(parent, width=width, height=height, bg=bg, highlightthickness=0)

        self.command = command
        self.cornerradius = cornerradius
        self.fg = fg
        self.text = text
        self.text_color = text_color

        self._rect_id = self.create_rounded_rect(2, 2, width - 2, height - 2, cornerradius, fill=fg, outline="")
        self._text_id = self.create_text(width / 2, height / 2, text=text, fill=text_color,
                                         font=("Segoe UI", 10, "bold"))

        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_hover)
        self.bind("<Leave>", self._on_leave)

    def create_rounded_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [
            x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r,
            x2, y2, x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)

    def _on_click(self, event):
        if self.command:
            try:
                self.command()
            except TypeError:
                self.command(event)

    def _on_hover(self, event):
        try:
            self.itemconfig(self._rect_id, fill=self._lighten_color(self.fg, 0.18))
        except Exception:
            pass

    def _on_leave(self, event):
        try:
            self.itemconfig(self._rect_id, fill=self.fg)
        except Exception:
            pass

    def _lighten_color(self, hexcolor, factor=0.1):
        hexcolor = hexcolor.lstrip("#")
        r = int(hexcolor[0:2], 16)
        g = int(hexcolor[2:4], 16)
        b = int(hexcolor[4:6], 16)
        r = int(min(255, r + (255 - r) * factor))
        g = int(min(255, g + (255 - g) * factor))
        b = int(min(255, b + (255 - b) * factor))
        return "#{:02x}{:02x}{:02x}".format(r, g, b)

class TwoColumnLayout(tk.Frame):
    def __init__(self, parent, app, left_title, left_subtitle, right_title):
        from config import BACKGROUND_LIGHT, CARD_WHITE, TEXT_DARK, TEXT_SUB, BUTTON_BLUE
        super().__init__(parent, bg=BACKGROUND_LIGHT)
        self.pack(fill="both", expand=True)
        self.app = app

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        left_frame = tk.Frame(self, bg=BACKGROUND_LIGHT)
        left_frame.grid(row=0, column=0, sticky="nsew")
        left_center = tk.Frame(left_frame, bg=BACKGROUND_LIGHT)
        left_center.pack(expand=True)

        tk.Label(left_center, text=left_title, fg=BUTTON_BLUE, bg=BACKGROUND_LIGHT,
                 font=("Segoe UI", 48, "bold")).pack()
        tk.Label(left_center, text=left_subtitle, fg=TEXT_SUB, bg=BACKGROUND_LIGHT,
                 font=("Segoe UI", 12)).pack(pady=10)

        right_frame = tk.Frame(self, bg=CARD_WHITE)
        right_frame.grid(row=0, column=1, sticky="nsew")
        right_center = tk.Frame(right_frame, bg=CARD_WHITE)
        right_center.pack(expand=True, padx=80, pady=80)

        tk.Label(right_center, text=right_title, bg=CARD_WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 26, "bold")).pack(pady=20)

        self.left_center = left_center
        self.right_center = right_center