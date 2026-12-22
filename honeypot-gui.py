"""View connection records created by honeypot.py."""
import csv
import tkinter as tk
from pathlib import Path
from tkinter import ttk

LOG_FILE = Path(__file__).with_name("connections.csv")
REFRESH_MS = 3000


class HoneypotViewer:
    def __init__(self, window):
        self.window = window
        self.window.title("Sentinel Honeypot — Connection Records")
        self.window.geometry("760x440")
        self.window.minsize(560, 300)

        ttk.Label(
            window,
            text="Sentinel Honeypot",
            font=("Segoe UI", 18, "bold"),
        ).pack(pady=(16, 4))
        ttk.Label(
            window,
            text="Recorded connection metadata only — no login details are collected.",
        ).pack(pady=(0, 12))

        columns = ("timestamp_utc", "source_ip", "source_port")
        self.table = ttk.Treeview(window, columns=columns, show="headings", height=12)
        self.table.heading("timestamp_utc", text="Timestamp (UTC)")
        self.table.heading("source_ip", text="Source IP")
        self.table.heading("source_port", text="Source Port")
        self.table.column("timestamp_utc", width=300, anchor="w")
        self.table.column("source_ip", width=180, anchor="w")
        self.table.column("source_port", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=4)
        scrollbar.pack(side="left", fill="y", padx=(0, 16), pady=4)

        footer = ttk.Frame(window)
        footer.pack(fill="x", padx=16, pady=(8, 14))
        self.status = ttk.Label(footer, text="")
        self.status.pack(side="left", fill="x", expand=True)
        ttk.Button(footer, text="Refresh now", command=self.refresh).pack(side="right")

        self.refresh()

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)

        if not LOG_FILE.exists():
            self.status.config(text="No log file yet. Start honeypot.py and make a local test connection.")
        else:
            try:
                with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
                    rows = list(csv.DictReader(file))
                for row in rows:
                    self.table.insert(
                        "",
                        "end",
                        values=(row.get("timestamp_utc", ""), row.get("source_ip", ""), row.get("source_port", "")),
                    )
                self.status.config(text=f"Showing {len(rows)} record(s) from {LOG_FILE.name}. Auto-refreshes every 3 seconds.")
            except (OSError, csv.Error) as error:
                self.status.config(text=f"Could not read the CSV log: {error}")

        self.window.after(REFRESH_MS, self.refresh)


if __name__ == "__main__":
    root = tk.Tk()
    app = HoneypotViewer(root)
    root.mainloop()
