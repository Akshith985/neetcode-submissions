from collections import OrderedDict, defaultdict


class LFUCache:

    def __init__(self, capacity: int) -> None:
        self.cap = capacity
        self.min_freq = 0
        self.key_to_val_freq: dict[int, tuple[int, int]] = {}
        self.freq_to_keys: defaultdict[int, OrderedDict[int, None]] = defaultdict(OrderedDict)

    def _touch(self, key: int, new_val: int | None = None) -> int:
        val, freq = self.key_to_val_freq[key]
        if new_val is not None:
            val = new_val

        bucket = self.freq_to_keys[freq]
        del bucket[key]
        if not bucket:
            del self.freq_to_keys[freq]
            if self.min_freq == freq:
                self.min_freq += 1

        new_freq = freq + 1
        self.freq_to_keys[new_freq][key] = None
        self.key_to_val_freq[key] = (val, new_freq)
        return val

    def get(self, key: int) -> int:
        if key not in self.key_to_val_freq:
            return -1
        return self._touch(key)

    def put(self, key: int, value: int) -> None:
        if self.cap <= 0:
            return

        if key in self.key_to_val_freq:
            self._touch(key, value)
            return

        if len(self.key_to_val_freq) >= self.cap:
            evict_bucket = self.freq_to_keys[self.min_freq]
            evict_key, _ = evict_bucket.popitem(last=False)
            if not evict_bucket:
                del self.freq_to_keys[self.min_freq]
            del self.key_to_val_freq[evict_key]

        self.key_to_val_freq[key] = (value, 1)
        self.freq_to_keys[1][key] = None
        self.min_freq = 1