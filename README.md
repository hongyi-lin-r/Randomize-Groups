# Randomize Groups

A simple desktop tool to shuffle and reassign groups **without allowing any group to remain in the same main category**.
Built for non-technical users — just double-click the `.exe` file and use the window interface.

---

## ✨ Features

* Easy-to-use graphical interface (no command line needed)
* Customizable separator (default: `-`)
* Automatically removes duplicates and empty lines
* Ensures no group remains paired with its original main group
* One-click copy to clipboard

---

## 🧩 How It Works

Each group name can include a separator to identify the **main group**.
You can change the separator in the input field (default is `-`).

For example:

```
A-1
A-2
B-1
B-2
```

After randomization, no result will keep the same main group in the same position.
(e.g., `A-1` will never map to another `A-*` entry.)

---

## 🚀 How to Use

1. **Download the EXE file** (or build it yourself, see below).
2. **Open the app** — a window will appear.
3. **(Optional)** Change the separator (default is `-`).
4. **Paste your group list** in the left box (one per line).
5. Click **“Randomize Groups”**.
6. The shuffled results will appear in the right box.
7. Click **“Copy Result”** to copy to clipboard.

---

## 🛠 Build Instructions

To create a standalone `.exe` (no console window):

```bash
pyinstaller --onefile --windowed randomize.py
```

The executable will appear in the `dist/` folder as `randomize.exe`.

---

## 💡 Example

**Input**

```
A-1
A-2
B-1
B-2
```

**Output (one possible result)**

```
B-2
B-1
A-1
A-2
```

**If you change separator to `:`**

```
A:1
A:2
B:1
B:2
```

→ The logic still works the same way.

---

## 🧱 Requirements (for development)

* Python 3.8+
* Tkinter (comes with most Python installations)
* PyInstaller (for building the EXE)

Install PyInstaller if you don’t have it:

```bash
pip install pyinstaller
```

---

## 👤 Author

Developed by **Hong-Yi Lin**
Designed for non-technical teammates to easily shuffle group assignments with flexible separator options.
