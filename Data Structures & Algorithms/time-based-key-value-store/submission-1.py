class TimeMap:

    def __init__(self):
        self.store = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        values = self.store[key]
        l, r = 0, len(values) - 1
        ans = ""
        while l <= r:
            m = l + (r - l) // 2
            if values[m][1] <= timestamp:
                ans = values[m][0]
                l = m + 1
            else:
                r = m - 1
        return ans
        
