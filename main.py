class BankHisobi:
    def __init__(self, balans=0):
        self.balans = balans

    def pul_qo_yish(self, summa):
        self.balans += summa

    def pul_olish(self, summa):
        if summa > self.balans:
            print("Sizning balansingiz uchun pul olishga yetarli miqdor yo'q.")
        else:
            self.balans -= summa

    def get_balans(self):
        return self.balans
```

```python
# Misol uchun:
bank = BankHisobi(1000)
print(bank.get_balans())  # 1000

bank.pul_qo_yish(500)
print(bank.get_balans())  # 1500

bank.pul_olish(200)
print(bank.get_balans())  # 1300

bank.pul_olish(1500)
print(bank.get_balans())  # 1300
