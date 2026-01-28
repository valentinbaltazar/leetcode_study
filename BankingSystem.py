"""
SPEC: Simple Banking System

Level 1: Basic Account
- Create accounts with account_id
- deposit(account_id, amount): Add money, return new balance
- withdraw(account_id, amount): Remove money if sufficient funds, return new balance
                                Return -1 if insufficient funds

Level 2: Transfer Support
- transfer(from_id, to_id, amount): Transfer between accounts
                                    Return True if successful, False otherwise

Level 3: Transaction History
- get_history(account_id): Return list of (type, amount, balance_after) tuples
                           type is "deposit", "withdraw", "transfer_in", "transfer_out"

Level 4: Top Spenders
- top_spenders(n): Return list of account_ids sorted by total withdrawn (desc)
"""

import unittest
from collections import defaultdict

# Level 1 BankingSystem class

class BankingSystem:

    def __init__(self):
        self.account = defaultdict(int)
        self.account_history = defaultdict(list)
        self.account_withdraws = defaultdict(int)
    
    def create_account(self, account_id):
        self.account[account_id] = 0
    
    def deposit(self, account_id, amount):
        self.account[account_id] += amount

        # update history
        self.account_history[account_id].append(("deposit", amount, self.account[account_id]))

        return self.account[account_id]
    
    def withdraw(self, account_id, amount):
        if amount <= self.account[account_id]:
            self.account[account_id] -= amount
            
            # update history
            self.account_history[account_id].append(("withdraw", amount, self.account[account_id]))
            self.account_withdraws[account_id] += amount

            return self.account[account_id]
        else:
            return -1
    
    def transfer(self, from_id, to_id, amount):
        # first check if we have enough money
        if self.account[from_id] >= amount:
            # we have enough to withdraw
            self.withdraw(from_id, amount)

            # we can proceed with deposit of to_id
            self.deposit(to_id, amount)
            
            # update history
            self.account_history[from_id].append(("transfer_out", amount, self.account[from_id]))
            self.account_history[to_id].append(("transfer_in", amount, self.account[to_id]))
            return True
        else:
            return False
    
    def get_history(self, account_id):
        return self.account_history[account_id]

    def top_spenders(self, n):
        sort_n =  sorted([(k, v) for k,v in self.account_withdraws.items()], key=lambda x: x[1], reverse=True)
        return [x[0] for x in sort_n][:n]


class TestBankingSystem(unittest.TestCase):
    def test_level1_basic(self):
        bank = BankingSystem()
        bank.create_account("acc1")
        self.assertEqual(bank.deposit("acc1", 100), 100)
        self.assertEqual(bank.withdraw("acc1", 30), 70)
        self.assertEqual(bank.withdraw("acc1", 100), -1)
    
    def test_level2_transfer(self):
        bank = BankingSystem()
        bank.create_account("acc1")
        bank.create_account("acc2")
        bank.deposit("acc1", 100)
        self.assertTrue(bank.transfer("acc1", "acc2", 40))
        self.assertEqual(bank.withdraw("acc1", 60), 0)
        self.assertEqual(bank.withdraw("acc2", 40), 0)
        self.assertFalse(bank.transfer("acc1", "acc2", 10))
    
    def test_level3_history(self):
        bank = BankingSystem()
        bank.create_account("acc1")
        bank.deposit("acc1", 100)
        bank.withdraw("acc1", 30)
        history = bank.get_history("acc1")
        self.assertEqual(history[0], ("deposit", 100, 100))
        self.assertEqual(history[1], ("withdraw", 30, 70))
    
    def test_level4_top_spenders(self):
        bank = BankingSystem()
        for acc in ["a", "b", "c"]:
            bank.create_account(acc)
            bank.deposit(acc, 1000)
        bank.withdraw("a", 500)
        bank.withdraw("b", 200)
        bank.withdraw("c", 800)
        self.assertEqual(bank.top_spenders(2), ["c", "a"])


if __name__ == '__main__':
    unittest.main()