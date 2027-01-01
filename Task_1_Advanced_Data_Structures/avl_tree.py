
class AVLNode:
    def __init__(self, ticker, price, volume):
        self.ticker = ticker
        self.price = price
        self.volume = volume
        self.height = 1
        self.left = None
        self.right = None


class AVLTree:

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    def update_height(self, node):
        node.height = 1 + max(
            self.height(node.left),
            self.height(node.right)
        )

    def rotate_right(self, y):
        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        self.update_height(y)
        self.update_height(x)

        return x

    def rotate_left(self, x):
        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        self.update_height(x)
        self.update_height(y)

        return y

    def insert(self, node, ticker, price, volume):
        if node is None:
            return AVLNode(ticker, price, volume)

        if ticker < node.ticker:
            node.left = self.insert(
                node.left, ticker, price, volume
            )
        elif ticker > node.ticker:
            node.right = self.insert(
                node.right, ticker, price, volume
            )
        else:
            node.price = price
            node.volume = volume
            return node

        self.update_height(node)
        balance = self.balance(node)

        # Left Left
        if balance > 1 and ticker < node.left.ticker:
            return self.rotate_right(node)

        # Right Right
        if balance < -1 and ticker > node.right.ticker:
            return self.rotate_left(node)

        # Left Right
        if balance > 1 and ticker > node.left.ticker:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Right Left
        if balance < -1 and ticker < node.right.ticker:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def search(self, node, ticker):
        if node is None or node.ticker == ticker:
            return node

        if ticker < node.ticker:
            return self.search(node.left, ticker)

        return self.search(node.right, ticker)

    def minimum(self, node):
        while node.left:
            node = node.left
        return node

    def delete(self, node, ticker):
        if node is None:
            return node

        if ticker < node.ticker:
            node.left = self.delete(node.left, ticker)

        elif ticker > node.ticker:
            node.right = self.delete(node.right, ticker)

        else:
            if node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            successor = self.minimum(node.right)

            node.ticker = successor.ticker
            node.price = successor.price
            node.volume = successor.volume

            node.right = self.delete(
                node.right, successor.ticker
            )

        self.update_height(node)
        balance = self.balance(node)

        if balance > 1 and self.balance(node.left) >= 0:
            return self.rotate_right(node)

        if balance > 1 and self.balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        if balance < -1 and self.balance(node.right) <= 0:
            return self.rotate_left(node)

        if balance < -1 and self.balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def display(self, node):
        if node:
            self.display(node.left)
            print(
                node.ticker,
                "Price:", node.price,
                "Volume:", node.volume
            )
            self.display(node.right)


if __name__ == "__main__":

    avl = AVLTree()
    root = None

    stocks = [
        ("AAPL", 195.50, 50000),
        ("TSLA", 245.30, 80000),
        ("MSFT", 420.20, 60000),
        ("AMZN", 185.70, 45000),
        ("GOOGL", 175.40, 70000)
    ]

    for ticker, price, volume in stocks:
        root = avl.insert(root, ticker, price, volume)

    print("AVL TREE")
    print("\nAll Stock Records:")
    avl.display(root)

    print("\nSearching for MSFT:")
    result = avl.search(root, "MSFT")

    if result:
        print("Ticker:", result.ticker)
        print("Price:", result.price)
        print("Volume:", result.volume)
    else:
        print("Stock not found")

    print("\nDeleting TSLA:")
    root = avl.delete(root, "TSLA")

    print("\nStock Records After Deletion:")
    avl.display(root)
