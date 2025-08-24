import json
import os

class MiniDB:
    def __init__(self, filename='minidb.json'):
        self.filename = filename
        self.data = {}
        self._load()

    def _load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                try:
                    self.data = json.load(f)
                except json.JSONDecodeError:
                    self.data = {}
        else:
            self._save()

    def _save(self):
        with open(self.filename, 'w') as f:
            json.dump(self.data, f, indent=4)

    def insert(self, key, value):
        if key in self.data:
            raise KeyError(f"Key '{key}' already exists.")
        self.data[key] = value
        self._save()

    def get(self, key):
        return self.data.get(key, None)

    def update(self, key, value):
        if key not in self.data:
            raise KeyError(f"Key '{key}' does not exist.")
        self.data[key] = value
        self._save()

    def delete(self, key):
        if key in self.data:
            del self.data[key]
            self._save()
        else:
            raise KeyError(f"Key '{key}' does not exist.")

    def all(self):
        return self.data

# 使用範例
if __name__ == "__main__":
    db = MiniDB()

    db.insert("name", "Alice")
    print("Get name:", db.get("name"))

    db.update("name", "Bob")
    print("Updated name:", db.get("name"))

    db.delete("name")
    print("Deleted name:", db.get("name"))

    db.insert("age", 30)
    db.insert("city", "Taipei")
    print("All data:", db.all())
