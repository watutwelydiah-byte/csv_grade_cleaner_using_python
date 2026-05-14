import csv
class GradeCleaner:

    def __init__(self, student_name, cat_1, cat_2, exam, total):
        self.student_name = student_name
        self.cat_1 = cat_1
        self.cat_2 = cat_2
        self.exam = exam
        self.total = total
        self.students_processed = 0
    
    def __str__(self):
        return f'{self.students_processed} students.'

    def __repr__(self):
        return 'GradeCleaner()'

    def clean_name(self, name):
        return name.lower().replace(' ', '_')

    def fill_missing(self, value):
        cleaned = str(value).strip()
        if cleaned == "" or not cleaned.isdigit():
            return 0 
        return int(cleaned)

    def calculate_total(self, cat_1, cat_2, exam, total):
        if total == 0:
            return int(cat_1) + int(cat_2) + int(exam)
        return total

    def process_file(self, input_file, output_file):
        with open(input_file, 'r',newline="") as infile, open(output_file, 'w',newline="") as outfile:
            reader = csv.reader(infile)
            writer = csv.writer(outfile)
    
            try:
                header = next(reader)
                clean_header = [h.strip().lower().replace(" ", "") for h in header]
                clean_header = [h.replace("cat2", "cat2") for h in clean_header]
                writer.writerow(["student_name", "cat1", "cat2", "exam", "total"])
            except StopIteration:
                print("Error: Empty file.")
                return
    
            for row in reader:
                if not any(row):
                    continue
                student_name = self.clean_name(row[0])
                cat_1     = self.fill_missing(row[1])
                cat_2     = self.fill_missing(row[2])
                exam      = self.fill_missing(row[3])
                raw_total = self.fill_missing(row[4]) if len(row) > 4 else 0
                total     = self.calculate_total(cat_1, cat_2, exam, raw_total)
                writer.writerow([student_name, cat_1, cat_2, exam, total])
                self.students_processed += 1
     
    
if __name__ == "__main__":
    cleaner = GradeCleaner("Mary", 20, 40, '', 60)
    cleaner.process_file(r"messy_grades.csv", r"clean_grades.csv")
    print(cleaner)