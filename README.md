# CSV Grade Cleaner

A Python program that cleans messy student grade data from a CSV file.

## What it does
- Cleans up messy student names (fixes capitalization and spaces)
- Fills in missing grades with 0
- Calculates missing totals automatically
- Outputs a clean, formatted CSV file

## Project Structure
csv_grade_cleaner_using_python/
├── grade_cleaner.py      # Main script
├── messy_grades.csv      # Sample messy data
└── README.md             # This file


## How to Run

1. Clone the repository
   git clone https://github.com/yourname/csv_grade_cleaner_using_python.git

2. Navigate into the folder
   cd csv_grade_cleaner_using_python

3. Run the script
   python grade_cleaner.py

4. Check the output
   A clean_grades.csv file will be created in the same folder.

## Input Format
Your messy CSV should have these columns:
student_name, cat_1, cat_2, exam, total

## Example
Input (messy_grades.csv):
MARY ann,  21,  , 30, 0

Output (clean_grades.csv):
mary_ann, 21, 0, 30, 51

## Requirements
- Python 3.x
- No external libraries needed (uses built-in csv module)

## Author
Lydiah Watutwe
watutwelydiah-byte
