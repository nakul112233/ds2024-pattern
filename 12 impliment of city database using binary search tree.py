class CityNode:
    def __init__(self, name, pop):
        self.name = name
        self.pop = pop
        self.left = self.right = None

class CityBST:
    def __init__(self):
        self.root = None

    def insert(self, r, n, p):
        if not r: return CityNode(n, p)
        if n.lower() < r.name.lower(): r.left = self.insert(r.left, n, p)
        elif n.lower() > r.name.lower(): r.right = self.insert(r.right, n, p)
        else: print(f"City '{n}' already exists."); 
        return r

    def search(self, r, n, c=0):
        if not r: return None, c
        c += 1
        if n.lower() == r.name.lower(): return r, c
        if n.lower() < r.name.lower(): return self.search(r.left, n, c)
        return self.search(r.right, n, c)

    def update(self, r, n, np):
        city, _ = self.search(r, n)
        if city: city.pop = np; print(f"Updated '{n}' to {np}.")
        else: print(f"City '{n}' not found.")

    def minNode(self, n):
        while n.left: n = n.left
        return n

    def delete(self, r, n):
        if not r: return r
        if n.lower() < r.name.lower(): r.left = self.delete(r.left, n)
        elif n.lower() > r.name.lower(): r.right = self.delete(r.right, n)
        else:
            if not r.left: return r.right
            if not r.right: return r.left
            t = self.minNode(r.right)
            r.name, r.pop = t.name, t.pop
            r.right = self.delete(r.right, t.name)
        return r

    def showAsc(self, r):
        if r:
            self.showAsc(r.left)
            print(f"{r.name}: {r.pop}")
            self.showAsc(r.right)

    def showDesc(self, r):
        if r:
            self.showDesc(r.right)
            print(f"{r.name}: {r.pop}")
            self.showDesc(r.left)

    def maxCmp(self, r):
        if not r: return 0
        return 1 + max(self.maxCmp(r.left), self.maxCmp(r.right))


# --- Main ---
bst = CityBST()
while True:
    print("\n--- City Management ---\n1.Add  2.Del  3.Update  4.Asc  5.Desc  6.Search  7.MaxCmp  8.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        n = input("City: "); p = int(input("Population: "))
        bst.root = bst.insert(bst.root, n, p)
    elif ch == '2':
        n = input("City to delete: ")
        bst.root = bst.delete(bst.root, n)
    elif ch == '3':
        n = input("City: "); p = int(input("New pop: "))
        bst.update(bst.root, n, p)
    elif ch == '4':
        print("\nAscending:"); bst.showAsc(bst.root)
    elif ch == '5':
        print("\nDescending:"); bst.showDesc(bst.root)
    elif ch == '6':
        n = input("City to search: ")
        city, c = bst.search(bst.root, n)
        if city: print(f"Found: {city.name}, Pop: {city.pop}, Comparisons: {c}")
        else: print(f"Not found after {c} comparisons.")
    elif ch == '7':
        print("Max comparisons:", bst.maxCmp(bst.root))
    elif ch == '8':
        print("Exiting..."); break
    else:
        print("Invalid choice.")
