
import heapq


class MaxHeap:

    def __init__(self):
        self.heap = []

    # Insert stock according to trading volume
    def insert(self, ticker, price, volume):
        heapq.heappush(
            self.heap,
            (-volume, ticker, price)
        )

    # Extract stock with highest trading volume
    def extract_max(self):
        if not self.heap:
            return None

        volume, ticker, price = heapq.heappop(self.heap)

        return ticker, price, -volume

    # Display stocks in priority order
    def display(self):
        for volume, ticker, price in sorted(self.heap):
            print(
                ticker,
                "Price:", price,
                "Volume:", -volume
            )


if __name__ == "__main__":

    max_heap = MaxHeap()

    stocks = [
        ("AAPL", 195.50, 50000),
        ("TSLA", 245.30, 80000),
        ("MSFT", 420.20, 60000),
        ("AMZN", 185.70, 45000),
        ("GOOGL", 175.40, 70000)
    ]

    for ticker, price, volume in stocks:
        max_heap.insert(ticker, price, volume)

    print("MAX-HEAP")
    print("\nStocks by Trading Volume:")
    max_heap.display()

    print("\nHighest Volume Stock:")
    result = max_heap.extract_max()

    print("Ticker:", result[0])
    print("Price:", result[1])
    print("Volume:", result[2])

    print("\nRemaining Stocks:")
    max_heap.display()
