class StudentNode:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.next = None
        self.prev = None

class StudentRecordManagement:
    def __init__(self):
        self.head = None

    def add_student(self, roll, name, marks):
        node = StudentNode(roll, name, marks)
        if not self.head:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = node
            node.prev = temp
        print(f"Student {name} added.")

    def delete_student(self, roll):
        t = self.head
        while t:
            if t.roll == roll:
                if t.prev: t.prev.next = t.next
                else: self.head = t.next
                if t.next: t.next.prev = t.prev
                print(f"Student {roll} deleted.")
                return
            t = t.next
        print(f"Student {roll} not found.")

    def update_student(self, roll, name=None, marks=None):
        t = self.head
        while t:
            if t.roll == roll:
                if name: t.name = name
                if marks: t.marks = marks
                print(f"Student {roll} updated.")
                return
            t = t.next
        print(f"Student {roll} not found.")

    def search_student(self, roll):
        t = self.head
        while t:
            if t.roll == roll:
                print(f"Found -> Roll:{t.roll}, Name:{t.name}, Marks:{t.marks}")
                return
            t = t.next
        print(f"Student {roll} not found.")

    def display(self):
        if not self.head:
            print("No records.")
            return
        print("\nRoll\tName\tMarks")
        t = self.head
        while t:
            print(f"{t.roll}\t{t.name}\t{t.marks}")
            t = t.next

    def sort_records(self, key="roll", order="asc"):
        if not self.head or not self.head.next:
            return
        swapped = True
        while swapped:
            swapped = False
            t = self.head
            while t.next:
                a, b = t, t.next
                cond = (a.roll > b.roll) if key=="roll" else (a.marks > b.marks)
                if order == "desc": cond = not cond
                if cond:
                    a.roll, b.roll = b.roll, a.roll
                    a.name, b.name = b.name, a.name
                    a.marks, b.marks = b.marks, a.marks
                    swapped = True
                t = t.next
        print(f"Sorted by {key} ({order}).")

if __name__ == "__main__":
    s = StudentRecordManagement()
    s.add_student(1, "Alex", 85)
    s.add_student(3, "Banty", 75)
    s.add_student(2, "Komal", 90)
    s.display()
    s.search_student(2)
    s.update_student(3, marks=80)
    s.delete_student(1)
    s.sort_records("marks", "desc")
    s.display()
