class HashTable:
    def __init__(self, size=101):
        self.size = size
        self.table = [[] for _ in range(size)]
    # Hash function
    def hash_function(self, ticker):
        return sum(ord(char) for char in ticker) % self.size
    # Insert or update stock price
    def insert(self, ticker, price):
        index = self.hash_function(ticker)
        for item in self.table[index]:
            if item[0] == ticker:
                item[1] = price
                return
        self.table[index].append([ticker, price])
    # Search stock price
    def search(self, ticker):
        index = self.hash_function(ticker)
        for item in self.table[index]:
            if item[0] == ticker:
                return item[1]
        return None
    # Delete stock record
    def delete(self, ticker):
        index = self.hash_function(ticker)
        for item in self.table[index]:
            if item[0] == ticker:
                self.table[index].remove(item)
                return True
        return False
if __name__ == "__main__":
    stocks = HashTable()
    records = [
        ("AAPL", 195.50),
        ("TSLA", 245.30),
        ("MSFT", 420.20),
        ("AMZN", 185.70),
        ("GOOGL", 175.40)
    ]
    for ticker, price in records:
        stocks.insert(ticker, price)
    print("HASH TABLE")
    print("\nSearching for AAPL:")
    print("Price:", stocks.search("AAPL"))
    print("\nSearching for TSLA:")
    print("Price:", stocks.search("TSLA"))
    print("\nDeleting MSFT:")
    stocks.delete("MSFT")
    print("MSFT after deletion:", stocks.search("MSFT"))
