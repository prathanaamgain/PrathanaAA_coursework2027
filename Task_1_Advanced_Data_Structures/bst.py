# BST 
class StockNode:
    def __init__(self, ticker, price, volume):
        self.ticker = ticker
        self.price = price
        self.volume = volume
        self.left = None
        self.right = None
class BinarySearchTree:
    def __init__(self):
        self.root = None
    # Insert stock record
    def insert(self, ticker, price, volume):
        self.root = self._insert(
            self.root, ticker, price, volume
        )
    def _insert(self, node, ticker, price, volume):
        if node is None:
            return StockNode(ticker, price, volume)
        if ticker < node.ticker:
            node.left = self._insert(
                node.left, ticker, price, volume
            )
        elif ticker > node.ticker:
            node.right = self._insert(
                node.right, ticker, price, volume
            )
        else:
            node.price = price
            node.volume = volume
        return node
    # Search stock by ticker
    def search(self, ticker):
        current = self.root
        while current is not None:
            if ticker == current.ticker:
                return current
            elif ticker < current.ticker:
                current = current.left
            else:
                current = current.right
        return None
    # Find minimum node
    def find_min(self, node):
        while node.left is not None:
            node = node.left
        return node
    # Delete stock record
    def delete(self, ticker):
        self.root = self._delete(self.root, ticker)
    def _delete(self, node, ticker):
        if node is None:
            return None
        if ticker < node.ticker:
            node.left = self._delete(node.left, ticker)
        elif ticker > node.ticker:
            node.right = self._delete(node.right, ticker)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            successor = self.find_min(node.right)
            node.ticker = successor.ticker
            node.price = successor.price
            node.volume = successor.volume
            node.right = self._delete(
                node.right, successor.ticker
            )
        return node
    # Display stocks in ticker order
    def display(self):
        self._inorder(self.root)
    def _inorder(self, node):
        if node is not None:
            self._inorder(node.left)
            print(
                node.ticker,
                "Price:", node.price,
                "Volume:", node.volume
            )
            self._inorder(node.right)
# Testing BST
if __name__ == "__main__":
    bst = BinarySearchTree()
    stocks = [
        ("AAPL", 195.50, 50000),
        ("TSLA", 245.30, 80000),
        ("MSFT", 420.20, 60000),
        ("AMZN", 185.70, 45000),
        ("GOOGL", 175.40, 70000)
    ]
    for ticker, price, volume in stocks:
        bst.insert(ticker, price, volume)
    print("BINARY SEARCH TREE")
    print("\nAll Stock Records:")
    bst.display()
    print("\nSearching for MSFT:")
    result = bst.search("MSFT")
    if result:
        print("Ticker:", result.ticker)
        print("Price:", result.price)
        print("Volume:", result.volume)
    else:
        print("Stock not found")
    print("\nDeleting TSLA:")
    bst.delete("TSLA")
    print("\nStock Records After Deletion:")
    bst.display()
