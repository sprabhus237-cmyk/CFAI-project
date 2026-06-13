"""
Examination Seating Arrangement System
"""

class Student:
    def __init__(self, ht, name, subject):
        self.ht = ht
        self.name = name
        self.subject = subject


class SeatingSystem:
    def __init__(self):
        self.students = []

    def get_input(self):
        print("\n===== EXAMINATION SEATING ARRANGEMENT =====\n")

        self.rows = int(input("Enter number of rows: "))
        self.cols = int(input("Enter number of columns: "))

        seats = self.rows * self.cols

        n = int(input("Enter number of students: "))

        if n > seats:
            print("Error: Students exceed available seats.")
            raise SystemExit

        for i in range(n):
            print(f"\nStudent {i+1}")
            ht = input("Hall Ticket: ")
            name = input("Name: ")
            subject = input("Subject: ")

            self.students.append(Student(ht, name, subject))

    def is_safe(self, grid, r, c, student):
        # Allow same-subject students anywhere; no adjacency constraint.
        return True

    def backtrack(self, idx, grid, used):
        if idx == len(self.students):
            return True

        for r in range(self.rows):
            for c in range(self.cols):

                if grid[r][c] is None:

                    for i, student in enumerate(self.students):

                        if i not in used and self.is_safe(grid, r, c, student):

                            grid[r][c] = student
                            used.add(i)

                            if self.backtrack(idx + 1, grid, used):
                                return True

                            grid[r][c] = None
                            used.remove(i)

        return False

    def run(self):

        self.get_input()

        grid = [[None for _ in range(self.cols)]
                for _ in range(self.rows)]

        success = self.backtrack(0, grid, set())

        if not success:
            print("\nNo valid seating arrangement found.")
            return

        print("\nSEATING PLAN IN TABLE FORMAT\n")

        print("+-----------+-----------+----------------------+----------------------+----------------------+")
        print("| Row       | Column    | Hall Ticket          | Name                 | Subject              |")
        print("+-----------+-----------+----------------------+----------------------+----------------------+")

        for r in range(self.rows):
            for c in range(self.cols):
                if grid[r][c]:
                    s = grid[r][c]
                    print(f"| {r+1:<9} | {c+1:<9} | {s.ht:<20} | {s.name:<20} | {s.subject:<20} |")
                else:
                    print(f"| {r+1:<9} | {c+1:<9} | {'Empty':<20} | {'-':<20} | {'-':<20} |")

        print("+-----------+-----------+----------------------+----------------------+----------------------+")


if __name__ == "__main__":
    SeatingSystem().run()