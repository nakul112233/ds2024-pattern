class Bucket:
    def __init__(self, local_depth):
        self.local_depth = local_depth
        self.items = {}

    def is_full(self, size):
        return len(self.items) >= size


class ExtendibleHashTable:
    def __init__(self, size=2):
        self.global_depth = 1
        self.size = size
        self.dir = [Bucket(1) for _ in range(2)]

    def _hash(self, key):
        return hash(key) & 0xFFFFFFF

    def _index(self, key):
        return self._hash(key) & ((1 << self.global_depth) - 1)

    def insert(self, key, val):
        i = self._index(key)
        b = self.dir[i]
        if key in b.items:
            b.items[key] = val
        elif not b.is_full(self.size):
            b.items[key] = val
        else:
            self._split(i)
            self.insert(key, val)

    def _split(self, i):
        old = self.dir[i]
        if old.local_depth == self.global_depth:
            self.dir += self.dir
            self.global_depth += 1
        new = Bucket(old.local_depth + 1)
        old.local_depth += 1
        items = list(old.items.items())
        old.items.clear()
        bit = 1 << (old.local_depth - 1)
        for j in range(len(self.dir)):
            if self.dir[j] is old and (j & bit):
                self.dir[j] = new
        for k, v in items:
            self.insert(k, v)
        print(f"Split done. GD={self.global_depth}")

    def search(self, key):
        i = self._index(key)
        return self.dir[i].items.get(key, None)

    def delete(self, key):
        i = self._index(key)
        if key in self.dir[i].items:
            del self.dir[i].items[key]
            print(f"Deleted {key}")
        else:
            print(f"{key} not found")

    def display(self):
        print("\n--- Table ---")
        seen = set()
        for i, b in enumerate(self.dir):
            if id(b) not in seen:
                seen.add(id(b))
                print(f"{i:0{self.global_depth}b}: {b.items}, LD={b.local_depth}")
        print("----------------")

if __name__ == "__main__":
    h = ExtendibleHashTable(2)
    h.insert(5, "A")
    h.insert(7, "B")
    h.insert(13, "C")
    h.insert(9, "D")
    h.display()
    print("Search(7):", h.search(7))
    h.delete(13)
    h.display()
