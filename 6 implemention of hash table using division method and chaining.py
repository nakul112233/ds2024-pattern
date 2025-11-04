class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        i = self.hash_function(key)
        for p in self.table[i]:
            if p[0] == key:
                p[1] = value
                print(f"Updated ({key}, {value})")
                return
        self.table[i].append([key, value])
        print(f"Inserted ({key}, {value}) at {i}")

    def search(self, key):
        i = self.hash_function(key)
        for p in self.table[i]:
            if p[0] == key:
                print(f"Found {key} → {p[1]} at {i}")
                return p[1]
        print(f"{key} not found.")
        return None

    def delete(self, key):
        i = self.hash_function(key)
        for p in self.table[i]:
            if p[0] == key:
                self.table[i].remove(p)
                print(f"Deleted {key} from {i}")
                return
        print(f"{key} not found.")

    def display(self):
        print("\nHash Table:")
        for i, chain in enumerate(self.table):
            print(f"{i}: {chain}")

if __name__ == "__main__":
    h = HashTable()
    h.insert(10, "Apple")
    h.insert(20, "Banana")
    h.insert(15, "Cherry")
    h.insert(25, "Mango")
    h.display()
    h.search(15)
    h.search(99)
    h.delete(20)
    h.delete(99)
    h.display()
