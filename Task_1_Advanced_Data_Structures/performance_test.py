import time
import random
import heapq

from bst import BinarySearchTree
from avl_tree import AVLTree
from max_heap import MaxHeap
from hash_table import HashTable
def generate_stocks(n):
    stocks = []
    for i in range(n):
        ticker = "STK" + str(i).zfill(6)
        price = round(random.uniform(10, 1000), 2)
        volume = random.randint(1000, 1000000)
        stocks.append((ticker, price, volume))
    random.shuffle(stocks)
    return stocks
def measure(name, records):
    n = len(records)
    if name == "BST":
        structure = BinarySearchTree()
    elif name == "AVL":
        structure = AVLTree()
        root = None
    elif name == "Max-Heap":
        structure = MaxHeap()
    else:
        structure = HashTable(size=n * 2)
    # INSERTION
    start = time.perf_counter()
    for ticker, price, volume in records:
        if name == "BST":
            structure.insert(ticker, price, volume)
        elif name == "AVL":
            root = structure.insert(root, ticker, price, volume)
        elif name == "Max-Heap":
            structure.insert(ticker, price, volume)
        else:
            structure.insert(ticker, price)
    insert_time = (time.perf_counter() - start) * 1000
    sample = random.sample(records, min(1000, n))
    # SEARCHING
    start = time.perf_counter()
    for ticker, price, volume in sample:
        if name == "BST":
            structure.search(ticker)
        elif name == "AVL":
            structure.search(root, ticker)
        elif name == "Max-Heap":
            for item in structure.heap:
                if item[1] == ticker:
                    break
        else:
            structure.search(ticker)
    search_time = (time.perf_counter() - start) * 1000
    # DELETION
    start = time.perf_counter()
    for ticker, price, volume in sample:
        if name == "BST":
            structure.delete(ticker)
        elif name == "AVL":
            root = structure.delete(root, ticker)
        elif name == "Max-Heap":
            for i, item in enumerate(structure.heap):
                if item[1] == ticker:
                    structure.heap.pop(i)
                    heapq.heapify(structure.heap)
                    break
        else:
            structure.delete(ticker)
    delete_time = (time.perf_counter() - start) * 1000

    return insert_time, search_time, delete_time
def main():
    random.seed(42)
    sizes = [1000, 10000, 100000]
    structures = ["BST", "AVL", "Max-Heap", "Hash Table"]
    print("\nPERFORMANCE TESTING RESULTS")
    print("-" * 75)
    print("{:<12} {:<12} {:>12} {:>12} {:>12}".format(
        "Structure", "Records", "Insert(ms)",
        "Search(ms)", "Delete(ms)"
    ))
    for size in sizes:
        records = generate_stocks(size)
        for name in structures:
            result = measure(name, records)
            print("{:<12} {:<12} {:>12.3f} {:>12.3f} {:>12.3f}".format(
                name, size, result[0], result[1], result[2]
            ))
        print("-" * 75)
if __name__ == "__main__":
    main()
