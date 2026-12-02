import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path


def select_file():
    path = filedialog.askopenfilename(
        filetypes=[("CSV Files", "*.csv")]
    )
    if path:
        file_path.set(path)


def clean_file():
    if not file_path.get():
        messagebox.showwarning(
            "Warning", "Please select a CSV file."
        )
        return

    try:
        source = Path(file_path.get())

        df = pd.read_csv(
            source,
            dtype=str,
            keep_default_na=False
        )

        original_rows = len(df)

        df.columns = (
            df.columns.str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
        )

        df = df.drop_duplicates()

        missing = df.apply(
            lambda col: col.str.strip().eq("").sum()
        ).sum()

        output = source.with_name(
            source.stem + "_cleaned.csv"
        )

        counter = 1

        while output.exists():
            output = source.with_name(
                f"{source.stem}_cleaned_{counter}.csv"
            )
            counter += 1

        df.to_csv(output, index=False)

        result.set(
            "Cleaning completed successfully!\n\n"
            f"Original rows: {original_rows}\n"
            f"Cleaned rows: {len(df)}\n"
            f"Duplicates removed: {original_rows - len(df)}\n"
            f"Empty cells: {missing}\n\n"
            f"Saved as: {output.name}"
        )

        messagebox.showinfo(
            "Success", f"File saved:\n{output}"
        )

    except Exception as error:
        messagebox.showerror("Error", str(error))


root = tk.Tk()
root.title("CSV Cleaner Pro 3.0")
root.geometry("600x460")
root.configure(bg="#f1f5f9")

file_path = tk.StringVar()
result = tk.StringVar(value="Select a CSV file to begin.")

tk.Label(
    root,
    text="CSV Cleaner Pro",
    font=("Arial", 24, "bold"),
    bg="#f1f5f9",
    fg="#172554"
).pack(pady=(25, 5))

tk.Label(
    root,
    text="Clean your CSV files in seconds",
    font=("Arial", 11),
    bg="#f1f5f9"
).pack(pady=5)

frame = tk.Frame(root, bg="#f1f5f9")
frame.pack(pady=20)

tk.Entry(
    frame,
    textvariable=file_path,
    width=45
).pack(side=tk.LEFT, padx=5)

tk.Button(
    frame,
    text="Browse",
    command=select_file
).pack(side=tk.LEFT)

tk.Button(
    root,
    text="Clean CSV File",
    command=clean_file,
    bg="#2563eb",
    fg="white",
    font=("Arial", 13, "bold"),
    width=30,
    height=2
).pack(pady=10)

tk.Label(
    root,
    textvariable=result,
    bg="white",
    fg="#166534",
    font=("Arial", 11),
    justify="left",
    wraplength=500,
    width=55,
    height=10
).pack(pady=15)

root.mainloop()
