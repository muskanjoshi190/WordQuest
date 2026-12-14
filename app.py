
"""WordQuest - a polished number game and text insights desktop application."""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from game import create_game, submit_guess, calculate_score
from word_counter import count_words

BG = "#090d1b"
PANEL = "#15172d"
PANEL2 = "#20213d"
PANEL3 = "#292b4b"
TEXT = "#f3f4ff"
MUTED = "#9295b8"
CYAN = "#19d7e5"
PURPLE = "#8057e8"
PINK = "#e34f91"
GOLD = "#ffbd4a"
GREEN = "#40d6ad"

class WordQuest(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WordQuest | Play Smart. Discover More.")
        self.geometry("1180x790")
        self.minsize(980, 700)
        self.configure(bg=BG)
        self.best_scores = {"Easy": 0, "Medium": 0, "Hard": 0}
        self.difficulty = tk.StringVar(value="Easy")
        self.game = None
        self.last_result = None
        self._setup_style()
        self._header()
        self._build_tabs()
        self._footer()
        self.new_game()

    def _setup_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL2, foreground=MUTED,
                        padding=(22, 13), font=("Segoe UI", 10, "bold"), borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", "#30315a")],
                  foreground=[("selected", CYAN)])
        style.configure("Treeview", background="#101329", fieldbackground="#101329",
                        foreground=TEXT, rowheight=32, borderwidth=0,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=PANEL3, foreground=CYAN,
                        font=("Segoe UI", 9, "bold"), relief="flat")
        style.map("Treeview", background=[("selected", "#41427a")])

    def _label(self, parent, text, size=10, color=TEXT, bold=False, bg=None, **kw):
        return tk.Label(parent, text=text, bg=bg or parent.cget("bg"), fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"), **kw)

    def _button(self, parent, text, command, bg=PANEL3, fg=TEXT, **kw):
        return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                         activebackground=CYAN, activeforeground=BG, relief="flat",
                         bd=0, cursor="hand2", font=("Segoe UI", 10, "bold"),
                         padx=16, pady=11, **kw)

    def _card(self, parent, padx=18, pady=16):
        return tk.Frame(parent, bg=PANEL, highlightthickness=1,
                        highlightbackground="#292b4b", padx=padx, pady=pady)

    def _header(self):
        h = tk.Frame(self, bg=BG)
        h.pack(fill="x", padx=30, pady=(22, 16))
        self._label(h, "WQ", 16, BG, True, bg=CYAN, padx=10, pady=7).pack(side="left")
        title = tk.Frame(h, bg=BG); title.pack(side="left", padx=13)
        self._label(title, "WordQuest", 25, TEXT, True).pack(anchor="w")
        self._label(title, "PLAY  •  ANALYZE  •  DISCOVER", 8, MUTED, True).pack(anchor="w")
        self._label(h, "YOUR PERSONAL CHALLENGE HUB", 9, GOLD, True).pack(side="right", pady=15)

    def _build_tabs(self):
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=26, pady=(0, 12))
        self.game_tab = tk.Frame(self.tabs, bg=BG, padx=8, pady=10)
        self.words_tab = tk.Frame(self.tabs, bg=BG, padx=8, pady=10)
        self.tabs.add(self.game_tab, text="  🎯  GUESS MASTER  ")
        self.tabs.add(self.words_tab, text="  ✦  TEXT INTELLIGENCE  ")
        self._build_game()
        self._build_words()

    def _footer(self):
        self._label(self, "WORDQUEST  /  PLAY SMART. DISCOVER MORE.", 8, MUTED, True).pack(pady=(0, 12))

    def _build_game(self):
        p = self.game_tab
        hero = self._card(p, 24, 20); hero.pack(fill="x", pady=(0, 12))
        self._label(hero, "GUESS MASTER", 23, CYAN, True).pack()
        self._label(hero, "Can you crack the code?", 11, MUTED).pack(pady=(4, 16))
        self.difficulty_row = tk.Frame(hero, bg=PANEL); self.difficulty_row.pack()
        self.diff_buttons = {}
        for name, rng, color in [("Easy", "1–100", "#276f88"), ("Medium", "1–500", "#56458d"), ("Hard", "1–1000", "#8a3d76")]:
            b = self._button(self.difficulty_row, f"{name.upper()}  ·  {rng}", lambda n=name: self.set_difficulty(n), color)
            b.pack(side="left", padx=6)
            self.diff_buttons[name] = b

        stats = tk.Frame(p, bg=BG); stats.pack(fill="x", pady=(0, 12))
        self.attempt_card = self._stat_card(stats, "ATTEMPTS", "0", CYAN)
        self.best_card = self._stat_card(stats, "BEST SCORE", "—", GREEN)
        self.range_card = self._stat_card(stats, "NUMBER RANGE", "1–100", GOLD)
        self.chance_card = self._stat_card(stats, "CHANCES LEFT", "7", PINK)

        game = self._card(p, 24, 20); game.pack(fill="both", expand=True)
        self._label(game, "ENTER YOUR GUESS", 9, MUTED, True).pack(anchor="w")
        row = tk.Frame(game, bg=PANEL); row.pack(fill="x", pady=(8, 14))
        self.guess_entry = tk.Entry(row, font=("Segoe UI", 19, "bold"), bg="#0c1022",
                                    fg=TEXT, insertbackground=CYAN, relief="flat",
                                    justify="center", width=16)
        self.guess_entry.pack(side="left", ipady=10)
        self.guess_entry.bind("<Return>", lambda _e: self.make_guess())
        self._button(row, "CHECK GUESS  →", self.make_guess, CYAN, BG).pack(side="left", padx=10)
        self._button(row, "↻ NEW GAME", self.new_game, PANEL3).pack(side="left")
        self.feedback = self._label(game, "A secret number is waiting. Make your first move!", 13, CYAN, True)
        self.feedback.pack(anchor="w", pady=(7, 12))
        self.progress = tk.Canvas(game, height=12, bg=PANEL2, highlightthickness=0)
        self.progress.pack(fill="x", pady=(0, 15))
        self.progress_bar = self.progress.create_rectangle(0, 0, 0, 12, fill=CYAN, width=0)
        self._label(game, "HOW TO PLAY", 9, GOLD, True).pack(anchor="w")
        self._label(game, "Choose a difficulty, enter a whole number, and follow the higher/lower hints. "
                          "You have 7 attempts. A faster win earns a higher score.", 10, MUTED,
                    wraplength=900, justify="left").pack(anchor="w", pady=(5, 0))

    def _stat_card(self, parent, heading, value, accent):
        card = self._card(parent, 16, 12); card.pack(side="left", fill="x", expand=True, padx=5)
        self._label(card, heading, 8, MUTED, True).pack(anchor="w")
        val = self._label(card, value, 19, accent, True); val.pack(anchor="w", pady=(5, 0))
        return val

    def set_difficulty(self, name):
        self.difficulty.set(name)
        for key, btn in self.diff_buttons.items():
            btn.configure(relief="sunken" if key == name else "flat",
                          highlightthickness=2 if key == name else 0,
                          highlightbackground=CYAN if key == name else PANEL)
        self.new_game()

    def new_game(self):
        limits = {"Easy": 100, "Medium": 500, "Hard": 1000}
        high = limits[self.difficulty.get()]
        self.game = create_game(1, high, 7)
        if hasattr(self, "guess_entry"):
            self.guess_entry.delete(0, tk.END)
            self.feedback.config(text=f"New {self.difficulty.get().lower()} round started. Make your first move!", fg=CYAN)
            self.attempt_card.config(text="0")
            self.best_card.config(text=str(self.best_scores[self.difficulty.get()]))
            self.range_card.config(text=f"1–{high}")
            self.chance_card.config(text="7")
            self._update_progress()

    def make_guess(self):
        raw = self.guess_entry.get().strip()
        try:
            if not raw or not raw.isdigit():
                raise ValueError("Enter a whole number using digits only.")
            result, _ = submit_guess(self.game, int(raw))
        except ValueError as exc:
            messagebox.showwarning("Invalid guess", str(exc))
            return
        self.guess_entry.delete(0, tk.END)
        attempts = self.game["attempts"]
        left = self.game["max_attempts"] - attempts
        self.attempt_card.config(text=str(attempts))
        self.chance_card.config(text=str(left))
        self._update_progress()
        if result == "correct":
            score = calculate_score(self.game["max_attempts"], attempts)
            name = self.difficulty.get()
            self.best_scores[name] = max(self.best_scores[name], score)
            self.best_card.config(text=str(self.best_scores[name]))
            self.feedback.config(text=f"✦ CODE CRACKED!  You found it in {attempts} attempt(s) · Score {score}/100", fg=GREEN)
            messagebox.showinfo("Victory!", f"You cracked the code: {self.game['secret']}\\nScore: {score}/100")
        elif result == "lost":
            self.feedback.config(text=f"ROUND COMPLETE  ·  The secret number was {self.game['secret']}.", fg=GOLD)
            messagebox.showinfo("Round complete", f"Good effort! The number was {self.game['secret']}.")
        elif result == "high":
            self.feedback.config(text="TOO HIGH  ↓   Try a smaller number.", fg=GOLD)
        else:
            self.feedback.config(text="TOO LOW  ↑   Try a bigger number.", fg=CYAN)

    def _update_progress(self):
        self.progress.update_idletasks()
        w = max(1, self.progress.winfo_width())
        self.progress.coords(self.progress_bar, 0, 0,
                             w * self.game["attempts"] / self.game["max_attempts"], 12)

    def _build_words(self):
        p = self.words_tab
        intro = self._card(p, 20, 15); intro.pack(fill="x", pady=(0, 10))
        self._label(intro, "ANALYZE YOUR TEXT", 19, CYAN, True).pack(anchor="w")
        self._label(intro, "Deep text intelligence, instantly. Upload a plain-text file to reveal its patterns.",
                    9, MUTED).pack(anchor="w", pady=(3, 12))
        bar = tk.Frame(intro, bg=PANEL); bar.pack(fill="x")
        self.file_path = tk.StringVar(value="No file selected")
        tk.Entry(bar, textvariable=self.file_path, state="readonly", bg="#0c1022", fg=MUTED,
                 readonlybackground="#0c1022", relief="flat", font=("Segoe UI", 10)).pack(
                     side="left", fill="x", expand=True, ipady=10)
        self._button(bar, "BROWSE FILES", self.browse_file, PANEL3).pack(side="left", padx=7)
        self._button(bar, "ANALYZE TEXT  →", self.analyze_file, CYAN, BG).pack(side="left")
        self.composition = tk.Canvas(intro, height=18, bg=PANEL2, highlightthickness=0)
        self.composition.pack(fill="x", pady=(13, 0))
        self.composition_text = self.composition.create_text(8, 9, anchor="w", fill=TEXT,
                                                              font=("Segoe UI", 8, "bold"),
                                                              text="CONTENT  —     /     FUNCTION WORDS  —")
        metrics = tk.Frame(p, bg=BG); metrics.pack(fill="x", pady=(0, 10))
        self.total_metric = self._stat_card(metrics, "TOTAL WORDS", "—", CYAN)
        self.unique_metric = self._stat_card(metrics, "UNIQUE WORDS", "—", PURPLE)
        self.paragraph_metric = self._stat_card(metrics, "PARAGRAPHS", "—", GOLD)
        self.avg_metric = self._stat_card(metrics, "AVG. WORDS / LINE", "—", GREEN)
        self.question_metric = self._stat_card(metrics, "QUESTIONS", "—", PINK)
        lower = tk.Frame(p, bg=BG); lower.pack(fill="both", expand=True)
        left = self._card(lower, 16, 12); left.pack(side="left", fill="both", expand=True, padx=(0, 6))
        right = self._card(lower, 16, 12); right.pack(side="left", fill="both", expand=True, padx=(6, 0))
        self._label(left, "TOP WORDS", 10, TEXT, True).pack(anchor="w")
        self._label(left, "Most frequent words in your document", 8, MUTED).pack(anchor="w", pady=(2, 8))
        self.word_table = ttk.Treeview(left, columns=("word", "count"), show="headings", height=8)
        self.word_table.heading("word", text="WORD"); self.word_table.heading("count", text="FREQUENCY")
        self.word_table.column("word", width=250, anchor="w"); self.word_table.column("count", width=90, anchor="center")
        self.word_table.pack(fill="both", expand=True)
        self._label(right, "WORD LENGTH DISTRIBUTION", 10, TEXT, True).pack(anchor="w")
        self._label(right, "A visual breakdown of word sizes", 8, MUTED).pack(anchor="w", pady=(2, 8))
        self.chart = tk.Canvas(right, bg="#101329", highlightthickness=0, height=210)
        self.chart.pack(fill="both", expand=True)
        self.chart.bind("<Configure>", lambda _e: self._draw_chart(self.last_result) if self.last_result else None)
        self.last_result = None

    def browse_file(self):
        path = filedialog.askopenfilename(title="Choose a text file",
                    filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if path:
            self.file_path.set(path)

    def analyze_file(self):
        path = self.file_path.get()
        if path == "No file selected":
            messagebox.showinfo("Choose a file", "Select a .txt file before analysis.")
            return
        try:
            result = count_words(path)
            with open(path, "r", encoding="utf-8") as f:
                raw = f.read()
        except (FileNotFoundError, ValueError, OSError) as exc:
            messagebox.showerror("Analysis failed", str(exc)); return
        self.last_result = result
        words = raw.split()
        lines = [line for line in raw.splitlines() if line.strip()]
        paragraphs = [p for p in raw.split("\\n\\n") if p.strip()]
        questions = raw.count("?")
        self.total_metric.config(text=f"{result['total_words']:,}")
        self.unique_metric.config(text=f"{result['unique_words']:,}")
        self.paragraph_metric.config(text=str(len(paragraphs)))
        self.avg_metric.config(text=f"{len(words) / max(1, len(lines)):.1f}")
        self.question_metric.config(text=str(questions))
        self.composition.itemconfig(self.composition_text,
            text=f"CONTENT  {result['unique_words']} UNIQUE WORDS     /     {result['total_words']} TOTAL WORDS")
        for item in self.word_table.get_children():
            self.word_table.delete(item)
        for word, count in result["top_words"]:
            self.word_table.insert("", "end", values=(word, count))
        self._draw_chart(result)

    def _draw_chart(self, result):
        if not result:
            return
        c = self.chart; c.delete("all")
        w = max(c.winfo_width(), 300); h = max(c.winfo_height(), 180)
        lengths = {}
        for word in result["frequencies"]:
            n = min(len(word), 12)
            lengths[n] = lengths.get(n, 0) + result["frequencies"][word]
        maxv = max(lengths.values(), default=1)
        left, bottom, top = 28, h - 30, 18
        c.create_line(left, top, left, bottom, fill="#3a3d60")
        c.create_line(left, bottom, w - 12, bottom, fill="#3a3d60")
        slots = max(1, w - left - 20)
        barw = max(9, slots / 15 * .58)
        for n in range(1, 13):
            x = left + (n - .5) * slots / 12
            val = lengths.get(n, 0)
            bh = (bottom - top) * val / maxv
            c.create_rectangle(x - barw/2, bottom - bh, x + barw/2, bottom,
                               fill=CYAN if val else PANEL3, outline="")
            c.create_text(x, bottom + 12, text=str(n), fill=MUTED, font=("Segoe UI", 8))
        c.create_text(left, 8, text="WORD COUNT", anchor="w", fill=MUTED, font=("Segoe UI", 7))

if __name__ == "__main__":
    WordQuest().mainloop()
