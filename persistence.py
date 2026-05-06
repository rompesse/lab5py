from structures import MyHashTable
from datetime import datetime
import json

class HashFile:
    def __init__(self, hashTable: MyHashTable):
        if hashTable is not None:
            self.hash = hashTable
        else:
            self.hash = MyHashTable()

    def save(self, path: str):
        items = []
        for item in self.hash.items:
            if item != ():
                items.append(item)
        json_string = json.dumps(items, ensure_ascii=False, indent=4)
        with open(path, "w", encoding="utf-8") as f:
            f.write(json_string)

    def open(self, path: str):
        items = []

        with open(path, "r", encoding="utf-8") as f:
            items = json.load(f)
        self.hash = MyHashTable(self.hash.capacity)
        for item in items:
            self.hash.put(item[0], item[1])

    def put_with_log(self, key, value):
        formatTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            self.hash.put(key, value)
            with open("history.log", "a", encoding="utf-8") as f:
                f.write(f"[{formatTime}] Додано елемент: {key}={value}\n")
        except:
            with open("history.log", "a", encoding="utf-8") as f:
                f.write(f"[{formatTime}] Сталася помилка при додаванні елемента: {key}={value}\n")



hf = HashFile(None)
hf.put_with_log("apple", 10)
hf.put_with_log("banana", 20)