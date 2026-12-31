# Exercises: episode 21

The code and the data files from the video are in `code/`. Run the programs inside of that folder.

## 1. The best day
Read `sales.csv` from the `code` folder. Show the total for every day, and which day was the best.

Test: 2027-01-04 has 7.50, 2027-01-05 has 6.00, 2027-01-06 has 3.50. The best day is 2027-01-04

## 2. Contacts in JSON
A contact has a phone number and an e-mail address. Load all contacts from `contacts.json` at the start, ask for a new one, and save everything. After a restart, everybody is still there.

## 3. Challenge: CSV to JSON
Ask for the name of a CSV file, like `sales.csv`. Write the same data to `sales.json`, as a list of dictionaries.

Tip: `list(csv.DictReader(file))` gives you the complete list, and `Path(name).with_suffix(".json")` changes the ending.

## Mini quiz
1. You want to send 500 payments to somebody who uses Excel. CSV or JSON?
2. `text = '{"a": [1, 2, 3]}'`. What is `json.loads(text)["a"][1]`?

Answers: 1) CSV. 2) 2, index 1 is the second value.
