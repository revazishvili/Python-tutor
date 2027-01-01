# Exercises: episode 24

The code from the video is in `code/`. First make a virtual environment and install the packages:

Mac and Linux: `python3 -m venv .venv`, then `source .venv/bin/activate`, then `pip install -r requirements.txt`

Windows: `python -m venv .venv`, then `.venv\Scripts\activate`, then `pip install -r requirements.txt`

## 1. A colorful code
Ask for a text and make a colorful QR code from it.

Tip: `segno.make_qr(text)` always makes a normal QR code. Plain `segno.make` can make a tiny "Micro QR" from a short text, and many phones can't read that.

Tip: `save("color.png", scale=12, dark="darkblue", light="white")`. Keep the dark color really dark, or phones can't read it. Always test it with your own phone.

## 2. A table with rich
Ask for products and prices until the user presses Enter. Show them in a table, with the total at the end.

## 3. Challenge: codes for a whole list
`links.csv` in this folder has names and links. Make one QR code for every row, in a folder `codes`.

## Mini quiz
1. What is the right order: install, activate, create?
2. What do you give to a friend, together with your code: `.venv` or `requirements.txt`?
3. Two projects need different versions of the same package. What do you do?

Answers: 1) create, activate, install. 2) `requirements.txt`. 3) One virtual environment for each project.
