class HistoryManager:
    def __init__(self):
        self.entries = []

    def add(self, entry: str):
        self.entries.append(entry)

    def get_all(self):
        return self.entries