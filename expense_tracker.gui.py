# =====================================================
# Personal Expense Tracker - GUI Version 
# Project 1 - CloudExify Python Internship
# =====================================================

import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# ---------------- CARTOONY THEME COLORS ----------------
BG_MAIN = "#1ae1a1"        
BG_CARD = "#1f2438"        
ACCENT = "#ff4081"      
ACCENT_2 = "#00e5ff"       
TEXT_LIGHT = "#ffffff"     
TEXT_MUTED = "#a6b1e1"     
DANGER = "#ff1744"         

# ---------------- FONTS ----------------
FONT_APP_TITLE = ("Comic Sans MS", 11, "bold")
FONT_TITLE = ("Comic Sans MS", 22, "bold")
FONT_HEADER = ("Comic Sans MS", 13, "bold")
FONT_NORMAL = ("Comic Sans MS", 11, "bold")
FONT_SMALL = ("Comic Sans MS", 9, "bold")

CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Other"]

# ---------------- ICON MAPPING ----------------
CATEGORY_ICONS = {
    "Food": "🍔",
    "Transport": "🚌",
    "Shopping": "🛍️",
    "Bills": "💡",
    "Other": "📦",
}

KEYWORD_ICONS = {
    "burger": "🍔", "pizza": "🍕", "coffee": "☕", "tea": "🍵",
    "chai": "🍵", "food": "🍽️", "lunch": "🍱", "dinner": "🍽️",
    "breakfast": "🍳", "grocery": "🛒", "groceries": "🛒",
    "bus": "🚌", "taxi": "🚕", "uber": "🚕", "careem": "🚕",
    "petrol": "⛽", "fuel": "⛽", "fare": "🚌", "rickshaw": "🛺",
    "bike": "🏍️", "car": "🚗", "flight": "✈️", "train": "🚆",
    "shirt": "👕", "clothes": "👕", "shoes": "👟", "bag": "👜",
    "electricity": "💡", "bill": "🧾", "internet": "🌐", "wifi": "🌐",
    "phone": "📱", "mobile": "📱", "rent": "🏠", "gas": "🔥",
    "water": "💧", "medicine": "💊", "doctor": "🩺", "hospital": "🏥",
    "movie": "🎬", "game": "🎮", "book": "📚", "gift": "🎁",
    "gym": "🏋️", "sport": "⚽",
}

# ---------------- STYLING HELPERS ----------------
def rounded_card(parent, **kwargs):
    frame = tk.Frame(parent, bg=BG_CARD, highlightbackground="#000000", highlightthickness=3, **kwargs)
    return frame

def style_button(btn, bg=ACCENT, fg="white", hover=None):
    hover = hover or bg
    btn.configure(
        bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
        font=FONT_NORMAL, bd=3, relief="raised", cursor="hand2",
        highlightbackground="#000000", highlightthickness=1,
        padx=14, pady=6,
    )
    btn.bind("<Enter>", lambda e: btn.configure(bg=hover, relief="raised"))
    btn.bind("<Leave>", lambda e: btn.configure(bg=bg, relief="raised"))

def get_icon(description, category):
    desc_lower = description.lower()
    for keyword, icon in KEYWORD_ICONS.items():
        if keyword in desc_lower:
            return icon
    return CATEGORY_ICONS.get(category, "📦")


# ---------------- DATA LAYER ----------------
expenses = []            
expense_id = 1          
FILE_NAME = "expenses.txt"


def load_expenses():
    global expense_id, expenses
    expenses.clear()    
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                data = line.split(",")
                if len(data) < 4:
                    continue
                expense = {
                    "id": int(data[0]),
                    "description": data[1],
                    "amount": float(data[2]),
                    "category": data[3],
                }
                expenses.append(expense)
                expense_id = max(expense_id, expense["id"] + 1)
    except FileNotFoundError:
        pass


def save_expenses():
    with open(FILE_NAME, "w") as file:
        for exp in expenses:
            file.write(f"{exp['id']},{exp['description']},{exp['amount']},{exp['category']}\n")


def add_expense_record(description, amount, category):
    global expense_id
    expense = {
        "id": expense_id,
        "description": description,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    expense_id += 1
    save_expenses()


def delete_expense_record(e_id):
    global expenses
    expenses = [e for e in expenses if e["id"] != e_id]
    save_expenses()


# =====================================================
# WINDOW 1: ADD EXPENSE
# =====================================================
class AddExpenseWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ Piggy Tracker — Add Expense ✨")
        self.root.geometry("480x740")
        self.root.minsize(480, 740)
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        self.category_var = tk.StringVar(value=CATEGORIES[0])

        self.build_ui()

    def build_ui(self):
        app_title_frame = tk.Frame(self.root, bg=BG_MAIN)
        app_title_frame.pack(fill="x", pady=(20, 0), padx=30)
        
        tk.Label(
            app_title_frame, text="⚡ PERSONAL EXPENSE TRACKER ⚡", font=FONT_APP_TITLE,
            bg=BG_MAIN, fg="#000000"
        ).pack(anchor="w")

        header = tk.Frame(self.root, bg=BG_MAIN)
        header.pack(fill="x", pady=(5, 10), padx=30)

        tk.Label(
            header, text="✨ Add New Expense! ✨", font=FONT_TITLE,
            bg=BG_MAIN, fg="#1f2438"
        ).pack(anchor="w")

        card = rounded_card(self.root)
        card.pack(fill="both", expand=False, padx=30, pady=15, ipady=20, ipadx=20)

        desc_label_row = tk.Frame(card, bg=BG_CARD)
        desc_label_row.pack(fill="x", padx=20, pady=(15, 5))
        tk.Label(desc_label_row, text="What did you buy? 🤔", font=FONT_NORMAL, bg=BG_CARD, fg=TEXT_MUTED).pack(side="left")

        desc_row = tk.Frame(card, bg=BG_CARD)
        desc_row.pack(fill="x", padx=20)

        self.icon_preview = tk.Label(
            desc_row, text="📦", font=("Segoe UI", 20), bg="#111524", fg=TEXT_LIGHT, width=3,
            highlightbackground="#000000", highlightthickness=2
        )
        self.icon_preview.pack(side="left", fill="y", ipady=4)

        self.desc_entry = tk.Entry(
            desc_row, font=FONT_NORMAL, bg="#111524", fg=TEXT_LIGHT,
            insertbackground=TEXT_LIGHT, relief="flat", highlightbackground="#000000", highlightthickness=2
        )
        self.desc_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(5, 0))
        self.desc_entry.bind("<KeyRelease>", lambda e: self.update_icon_preview())

        tk.Label(card, text="How much did it cost? 💸 (PKR)", font=FONT_NORMAL, bg=BG_CARD, fg=TEXT_MUTED).pack(
            anchor="w", padx=20, pady=(15, 5)
        )
        self.amount_entry = tk.Entry(
            card, font=FONT_NORMAL, bg="#111524", fg=TEXT_LIGHT,
            insertbackground=TEXT_LIGHT, relief="flat", highlightbackground="#000000", highlightthickness=2
        )
        self.amount_entry.pack(fill="x", padx=20, ipady=8)

        tk.Label(card, text="Choose Category 🏷️", font=FONT_NORMAL, bg=BG_CARD, fg=TEXT_MUTED).pack(
            anchor="w", padx=20, pady=(15, 5)
        )

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Custom.TCombobox",
            fieldbackground="#111524", background="#111524", foreground=TEXT_LIGHT,
            arrowcolor=TEXT_LIGHT, bordercolor="#000000", lightcolor=BG_CARD, darkcolor=BG_CARD,
            font=FONT_NORMAL
        )
        cat_combo = ttk.Combobox(
            card, textvariable=self.category_var, values=CATEGORIES,
            font=FONT_NORMAL, state="readonly", style="Custom.TCombobox"
        )
        cat_combo.pack(fill="x", padx=20, ipady=6)
        cat_combo.bind("<<ComboboxSelected>>", lambda e: self.update_icon_preview())

        add_btn = tk.Button(card, text="🚀  Add It!  🚀", command=self.handle_add)
        style_button(add_btn, bg=ACCENT, hover="#ff6e9c")
        add_btn.pack(fill="x", padx=20, pady=(25, 10))

        self.status_label = tk.Label(
            card, text="", font=FONT_SMALL, bg=BG_CARD, fg=ACCENT_2
        )
        self.status_label.pack(padx=20)

        footer = tk.Frame(self.root, bg=BG_MAIN)
        footer.pack(fill="x", padx=30, pady=(10, 15))

        self.count_label = tk.Label(
            footer, text=f"Total Expenses Logged: {len(expenses)}",
            font=FONT_SMALL, bg=BG_MAIN, fg="#000000"
        )
        self.count_label.pack(anchor="w")

        dash_btn = tk.Button(
            self.root, text="📊  Open Funky Dashboard  →", command=self.open_dashboard
        )
        style_button(dash_btn, bg=BG_CARD, fg=TEXT_LIGHT, hover="#2d3552")
        dash_btn.pack(fill="x", padx=30, pady=(0, 20))

    def update_icon_preview(self):
        description = self.desc_entry.get()
        category = self.category_var.get()
        self.icon_preview.configure(text=get_icon(description, category))

    def handle_add(self):
        description = self.desc_entry.get().strip()
        amount_text = self.amount_entry.get().strip()
        category = self.category_var.get()

        if not description:
            messagebox.showwarning("Oops! 😮", "Please enter a description.")
            return

        try:
            amount = float(amount_text)
            if amount <= 0:
                messagebox.showwarning("Hey! 🛑", "Amount must be positive!")
                return
        except ValueError:
            messagebox.showwarning("Uh oh! 🔢", "Please enter a valid number!")
            return

        add_expense_record(description, amount, category)

        self.desc_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.category_var.set(CATEGORIES[0])
        self.icon_preview.configure(text=CATEGORY_ICONS[CATEGORIES[0]])

        self.status_label.configure(text=f"🎉 '{description}' added!")
        self.count_label.configure(text=f"Total Expenses Logged: {len(expenses)}")

    def open_dashboard(self):
        dashboard_win = tk.Toplevel(self.root)
        DashboardWindow(dashboard_win, main_root=self.root)


# =====================================================
# WINDOW 2: DASHBOARD
# =====================================================
class DashboardWindow:
    def __init__(self, root, main_root=None):
        self.root = root
        self.main_root = main_root
        self.root.title("🎈 Piggy Tracker — Cool Dashboard 🎈")
        self.root.geometry("1020x740")
        self.root.minsize(950, 680)
        self.root.configure(bg=BG_MAIN)

        self.filter_var = tk.StringVar(value="All")

        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self.root, bg=BG_MAIN)
        header.pack(fill="x", padx=25, pady=(20, 10))

        tk.Label(
            header, text="📊 Playful Dashboard", font=FONT_TITLE,
            bg=BG_MAIN, fg="#1f2438"
        ).pack(side="left")

        refresh_btn = tk.Button(header, text="⟳ Refresh", command=self.refresh)
        style_button(refresh_btn, bg=BG_CARD, fg=TEXT_LIGHT, hover="#2d3552")
        refresh_btn.pack(side="right")

        exit_btn = tk.Button(header, text="💥 Exit App", command=self.save_and_exit)
        style_button(exit_btn, bg=DANGER, hover="#ff4d6d")
        exit_btn.pack(side="right", padx=(0, 10))

        save_btn = tk.Button(header, text="💾 Save Data", command=self.handle_save)
        style_button(save_btn, bg=ACCENT, fg="white", hover="#ff6e9c")
        save_btn.pack(side="right", padx=(0, 10))

        body = tk.Frame(self.root, bg=BG_MAIN)
        body.pack(fill="both", expand=True, padx=25, pady=10)

        left = tk.Frame(body, bg=BG_MAIN)
        left.pack(side="left", fill="both", expand=True)

        right = tk.Frame(body, bg=BG_MAIN, width=390)
        right.pack(side="right", fill="both", padx=(15, 0))
        right.pack_propagate(False)

        cards_row = tk.Frame(left, bg=BG_MAIN)
        cards_row.pack(fill="x", pady=(0, 15))

        total = sum(e["amount"] for e in expenses)
        self.total_card = self._summary_card(cards_row, "Total Spent! 🤑", f"PKR {total:,.2f}", ACCENT_2)
        self.total_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.count_card = self._summary_card(cards_row, "Swipes 💳", str(len(expenses)), ACCENT)
        self.count_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        cat_summary = {}
        for e in expenses:
            cat_summary[e["category"]] = cat_summary.get(e["category"], 0) + e["amount"]
        top_cat = max(cat_summary.items(), key=lambda x: x[1])[0] if expenses else "—"
        
        self.top_card = self._summary_card(cards_row, "Top Blackhole 🛒", top_cat, "#ffb86c")
        self.top_card.pack(side="left", fill="both", expand=True)

        table_card = rounded_card(left)
        table_card.pack(fill="both", expand=True)

        tk.Label(
            table_card, text="📜 History Log", font=FONT_HEADER,
            bg=BG_CARD, fg=TEXT_LIGHT
        ).pack(anchor="w", padx=15, pady=(12, 5))

        filter_row = tk.Frame(table_card, bg=BG_CARD)
        filter_row.pack(fill="x", padx=15, pady=(0, 10))

        tk.Label(filter_row, text="Filter Category:", font=FONT_NORMAL, bg=BG_CARD, fg=TEXT_MUTED).pack(
            side="left", padx=(0, 8)
        )

        filter_combo = ttk.Combobox(
            filter_row, textvariable=self.filter_var, values=["All"] + CATEGORIES,
            font=FONT_NORMAL, state="readonly", style="Custom.TCombobox", width=12
        )
        filter_combo.pack(side="left", padx=(0, 8))

        apply_btn = tk.Button(filter_row, text="Filter!", command=self.apply_filter)
        style_button(apply_btn, bg=ACCENT, hover="#ff6e9c")
        apply_btn.pack(side="left", padx=(0, 8))

        clear_btn = tk.Button(filter_row, text="Reset", command=self.clear_filter)
        style_button(clear_btn, bg=BG_MAIN, fg="#000000", hover="#a6fadc")
        clear_btn.pack(side="left")

        self.filter_total_label = tk.Label(
            filter_row, text="", font=FONT_SMALL, bg=BG_CARD, fg=ACCENT_2
        )
        self.filter_total_label.pack(side="left", padx=(15, 0))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Custom.Treeview",
            background="#111524", fieldbackground="#111524",
            foreground=TEXT_LIGHT, rowheight=30, font=FONT_NORMAL, borderwidth=0
        )
        style.configure(
            "Custom.Treeview.Heading",
            background=BG_CARD, foreground=ACCENT_2, font=FONT_HEADER, borderwidth=0
        )
        style.map("Custom.Treeview", background=[("selected", ACCENT)])

        columns = ("icon", "id", "description", "category", "amount")
        self.tree = ttk.Treeview(
            table_card, columns=columns, show="headings", style="Custom.Treeview", height=9
        )
        self.tree.heading("icon", text="")
        self.tree.heading("id", text="ID")
        self.tree.heading("description", text="Item Description")
        self.tree.heading("category", text="Category")
        self.tree.heading("amount", text="Cost (PKR)")
        self.tree.column("icon", width=40, anchor="center")
        self.tree.column("id", width=45, anchor="center")
        self.tree.column("description", width=190)
        self.tree.column("category", width=120, anchor="center")
        self.tree.column("amount", width=110, anchor="e")
        self.tree.pack(fill="x", expand=False, padx=15, pady=(0, 10))

        self.populate_table()

        del_btn = tk.Button(table_card, text="🗑  Zap Selected!", command=self.delete_selected)
        style_button(del_btn, bg=DANGER, hover="#ff4d6d")
        del_btn.pack(padx=15, pady=(0, 15), anchor="w")

        self.chart_card = rounded_card(right)
        self.chart_card.pack(fill="both", expand=True)

        tk.Label(
            self.chart_card, text="📊 Doughnut Chart", font=FONT_HEADER,
            bg=BG_CARD, fg=TEXT_LIGHT
        ).pack(anchor="w", padx=15, pady=(12, 5))

        self.chart_container = tk.Frame(self.chart_card, bg=BG_CARD, height=300)
        self.chart_container.pack(fill="x", expand=False, padx=10, pady=10)
        self.chart_container.pack_propagate(False)

        self.draw_chart()

        tk.Label(
            self.chart_card, text="Quick Summary List", font=FONT_HEADER,
            bg=BG_CARD, fg=TEXT_LIGHT
        ).pack(anchor="w", padx=15, pady=(5, 5))

        self.summary_list_frame = tk.Frame(self.chart_card, bg=BG_CARD)
        self.summary_list_frame.pack(fill="x", padx=15, pady=(0, 15))

        self.render_summary_list()

    def _summary_card(self, parent, title, value, color):
        card = rounded_card(parent)
        tk.Label(card, text=title, font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED).pack(
            anchor="w", padx=15, pady=(12, 2)
        )
        tk.Label(card, text=value, font=("Comic Sans MS", 15, "bold"), bg=BG_CARD, fg=color).pack(
            anchor="w", padx=15, pady=(0, 12)
        )
        return card

    def populate_table(self, category_filter=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = expenses
        if category_filter and category_filter != "All":
            rows = [e for e in expenses if e["category"].lower() == category_filter.lower()]

        for e in rows:
            icon = get_icon(e["description"], e["category"])
            self.tree.insert(
                "", "end",
                values=(icon, e["id"], e["description"], e["category"], f"{e['amount']:.2f}")
            )
        return rows

    def get_filtered_data_dict(self):
        category = self.filter_var.get()
        summary = {}
        
        if category and category != "All":
            for e in expenses:
                if e["category"].lower() == category.lower():
                    summary[e["description"]] = summary.get(e["description"], 0) + e["amount"]
        else:
            for e in expenses:
                summary[e["category"]] = summary.get(e["category"], 0) + e["amount"]
                
        return summary

    def draw_chart(self):
        for widget in self.chart_container.winfo_children():
            widget.destroy()

        summary = self.get_filtered_data_dict()

        fig = plt.Figure(figsize=(4, 4), dpi=95)
        fig.patch.set_facecolor(BG_CARD)
        ax = fig.add_subplot(111)
        ax.set_facecolor(BG_CARD)

        if summary:
            labels = list(summary.keys())
            values = list(summary.values())
            colors = ["#ff4081", "#00e5ff", "#ffb86c", "#ff1744", "#b388ff", "#80efff"]
            wedges, texts, autotexts = ax.pie(
                values, labels=labels, autopct="%1.1f%%", startangle=90,
                colors=colors[: len(labels)],
                textprops={"color": TEXT_LIGHT, "fontsize": 9, "fontname": "Comic Sans MS", "weight": "bold"}
            )
            for at in autotexts:
                at.set_color("#111111")
                at.set_fontsize(8)
                at.set_weight("bold")
        else:
            ax.pie([1], radius=1, colors=["#111524"], wedgeprops=dict(width=0.3, edgecolor="#000000", linewidth=2))
            ax.text(0, 0, "No data!", ha="center", va="center", color=TEXT_MUTED, fontname="Comic Sans MS", fontsize=11, weight="bold")
            ax.axis("off")

        canvas = FigureCanvasTkAgg(fig, master=self.chart_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def render_summary_list(self):
        for widget in self.summary_list_frame.winfo_children():
            widget.destroy()

        summary = self.get_filtered_data_dict()

        if not summary:
            tk.Label(
                self.summary_list_frame, text="Empty list! 🏝️",
                font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED
            ).pack(anchor="w")
            return

        grand_total = sum(summary.values())
        colors = ["#ff4081", "#00e5ff", "#ffb86c", "#ff1744", "#b388ff", "#80efff"]

        for i, (label_name, amount) in enumerate(summary.items()):
            percentage = (amount / grand_total) * 100 if grand_total > 0 else 0
            row = tk.Frame(self.summary_list_frame, bg=BG_CARD)
            row.pack(fill="x", pady=3)

            dot = tk.Label(row, text="●", font=FONT_NORMAL, bg=BG_CARD, fg=colors[i % len(colors)])
            dot.pack(side="left")

            tk.Label(
                row, text=label_name, font=FONT_NORMAL, bg=BG_CARD, fg=TEXT_LIGHT
            ).pack(side="left", padx=(6, 0))

            tk.Label(
                row, text=f"PKR {amount:,.2f}  ({percentage:.1f}%)",
                font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED
            ).pack(side="right")

    def apply_filter(self):
        category = self.filter_var.get()
        rows = self.populate_table(category_filter=category)
        total = sum(e["amount"] for e in rows)
        if category == "All":
            self.filter_total_label.configure(text="")
        else:
            self.filter_total_label.configure(
                text=f"{len(rows)} items — Total: PKR {total:,.2f}"
            )
        self.draw_chart()
        self.render_summary_list()

    def clear_filter(self):
        self.filter_var.set("All")
        self.populate_table()
        self.filter_total_label.configure(text="")
        self.draw_chart()
        self.render_summary_list()

    def handle_save(self):
        save_expenses()
        messagebox.showinfo("Saved! 🎉", "Data stored in expenses.txt safely!")

    def save_and_exit(self):
        confirm = messagebox.askyesno("Exit? 🦘", "Save items and exit app?")
        if not confirm:
            return
        save_expenses()
        if self.main_root is not None:
            self.main_root.destroy()
        else:
            self.root.destroy()

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Wait! 🛑", "Select an item from the list first!")
            return

        values = self.tree.item(selected[0], "values")
        e_id = int(values[1])

        confirm = messagebox.askyesno("Delete? 🔥", f"Are you sure you want to delete expense #{e_id}?")
        if confirm:
            delete_expense_record(e_id)
            self.refresh()

    def refresh(self):
        load_expenses()
        self.populate_table(category_filter=self.filter_var.get())
        self.draw_chart()
        self.render_summary_list()

        total = sum(e["amount"] for e in expenses)
        for widget in self.total_card.winfo_children():
            widget.destroy()
        for widget in self.count_card.winfo_children():
            widget.destroy()
        for widget in self.top_card.winfo_children():
            widget.destroy()

        tk.Label(self.total_card, text="Total Spent! 🤑", font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED).pack(anchor="w", padx=15, pady=(12, 2))
        tk.Label(self.total_card, text=f"PKR {total:,.2f}", font=("Comic Sans MS", 15, "bold"), bg=BG_CARD, fg=ACCENT_2).pack(anchor="w", padx=15, pady=(0, 12))

        tk.Label(self.count_card, text="Swipes 💳", font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED).pack(anchor="w", padx=15, pady=(12, 2))
        tk.Label(self.count_card, text=str(len(expenses)), font=("Comic Sans MS", 15, "bold"), bg=BG_CARD, fg=ACCENT).pack(anchor="w", padx=15, pady=(0, 12))

        cat_summary = {}
        for e in expenses:
            cat_summary[e["category"]] = cat_summary.get(e["category"], 0) + e["amount"]
        top_cat = max(cat_summary.items(), key=lambda x: x[1])[0] if expenses else "—"
        
        tk.Label(self.top_card, text="Top Blackhole 🛒", font=FONT_SMALL, bg=BG_CARD, fg=TEXT_MUTED).pack(anchor="w", padx=15, pady=(12, 2))
        tk.Label(self.top_card, text=top_cat, font=("Comic Sans MS", 15, "bold"), bg=BG_CARD, fg="#ffb86c").pack(anchor="w", padx=15, pady=(0, 12))


# =====================================================
# MAIN
# =====================================================
def main():
    load_expenses()     
    root = tk.Tk()
    AddExpenseWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
