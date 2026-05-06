from rich import print
from structures import MyHashTable
from structures import BinarySearchTree

print("[bold green]Успішний імпорт модулів[/bold green]")

hashTable = MyHashTable()
binTree = BinarySearchTree()

print("[bold green]Екземпляри класів успішно створені[/bold green]")

print("[bold yellow]Додавання елементів у хеш-таблицю[/bold yellow]")

hashTable["apple"] = 10
hashTable["banana"] = 20
hashTable["cherry"] = 30

print("[bold green]Елементи додані![/bold green]")

for key in hashTable:
    print(f"[italic]{key} = {hashTable[key]}[/italic]")

print("[bold yellow]Шукаємо не існуючий ключ[/bold yellow]")

if hashTable.get("tomato") is None:
    print("[bold red]Елемент за ключем tomato не знайдено[/bold red]")