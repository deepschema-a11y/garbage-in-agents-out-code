"""budget.py - a simple cap on lookups for one task."""
class Budget:
    def __init__(self, calls=50):
        self.left = calls

    def spend(self):
        if self.left <= 0:
            raise RuntimeError("lookup budget used up; report a partial view")
        self.left -= 1

if __name__ == "__main__":
    b = Budget(2)
    b.spend(); b.spend()
    try:
        b.spend()
    except RuntimeError as e:
        print(e)
