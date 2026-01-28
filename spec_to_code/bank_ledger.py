# bank_ledger.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


class BankLedger:
    """
    Implement per the spec in test_bank_ledger.py.

    Key design suggestion:
    - Maintain canonical IDs with an alias/parent map (union-find or simple redirect map).
    - Store balances & history on canonical accounts only.
    - For scheduled transfers, store records keyed by transfer_id.
    """

    def __init__(self) -> None:
        self.accounts = {}
        self.transactions = {}

        
    def entry(self, ts, kind, amount, other, ref, status):
        # Helper to build expected dicts
        return {
            "ts": ts,
            "kind": kind,
            "amount": amount,
            "other": other,
            "ref": ref,
            "status": status,
        }

    # -------------------------
    # Level 1
    # -------------------------
    def create_account(self, account_id: str) -> bool:
        if account_id in self.accounts.keys():
            return False
        else:
            self.accounts[account_id] = 0
            self.transactions[account_id] = []
            return True

    def deposit(self, account_id: str, amount: int, ts: int) -> int:
        if account_id not in self.accounts.keys():
            raise ValueError
        elif amount <= 0:
            raise ValueError
        else:
            self.accounts[account_id] += amount
            # now has full history
            h = self.entry(ts, "deposit", amount, None, None, "success")
            self.transactions[account_id].append(h)

            # return balance
            return self.accounts[account_id]
    
    
    def withdraw(self, account_id: str, amount: int, ts: int) -> int:
        if account_id not in self.accounts.keys():
            raise ValueError
        elif amount <= 0:
            raise ValueError
        elif amount > self.accounts[account_id]:
            return -1
        else:
            self.accounts[account_id] -= amount
            # now has full history
            h = self.entry(ts, "withdraw", amount, None, None, "success")
            self.transactions[account_id].append(h)

            # return balance
            return self.accounts[account_id]


    def get_balance(self, account_id: str) -> int:
        if account_id in self.accounts.keys():
            return self.accounts[account_id]
        else:
            raise ValueError

    # -------------------------
    # Level 2
    # -------------------------
    def transfer(self, src: str, dst: str, amount: int, ts: int) -> bool:
        if src not in self.accounts or dst not in self.accounts:
            raise ValueError
        elif amount <= 0:
            raise ValueError
        elif amount > self.accounts[src]:
            return False
        else:
            # complete transfer
            self.accounts[src] -= amount
            self.accounts[dst] += amount

            # now has full history
            h_src = self.entry(ts, "transfer_out", amount, dst, None, "success")
            self.transactions[src].append(h_src)

            # now has full history
            h_dst  = self.entry(ts, "transfer_in", amount, src, None, "success")
            self.transactions[dst].append(h_dst)

            return True

    def get_transaction_count(self, account_id: str) -> int:
        if account_id not in self.transactions:
            raise ValueError
        else:
            return len(self.transactions[account_id])

    # -------------------------
    # Level 3
    # -------------------------
    def get_history(
        self,
        account_id: str,
        start_ts: Optional[int] = None,
        end_ts: Optional[int] = None,
    ) -> List[dict]:
        if start_ts is not None and end_ts is not None:
            # return range
            return [x for x in self.transactions[account_id] if (start_ts <= x['ts'] <= end_ts)]
        else:
            return self.transactions[account_id]

    def top_spenders(
        self,
        n: int,
        start_ts: Optional[int] = None,
        end_ts: Optional[int] = None,
    ) -> List[str]:
        # print(self.transactions.items())
        if start_ts is not None and end_ts is not None:
            totals = []
            for k,v in self.transactions.items():
                s = [x["amount"] for x in v if (start_ts <= x['ts'] <= end_ts) and x["kind"]=="withdraw"]
                print(k,s)
                totals.append((k,sum(s)))
            tops = sorted(totals, key=lambda x: (-x[1], x[0]))[:n]
            print("tops", tops)
            return [p[0] for p in tops]
        else:
            totals = []
            for k,v in self.transactions.items():
                s = sum([x["amount"] for x in v if x["kind"]=="withdraw"])
                totals.append((k,s))
            tops = sorted(totals, key=lambda x: (-x[1], x[0]))[:n]

            return [p[0] for p in tops]

    # -------------------------
    # Level 4
    # -------------------------
    def schedule_transfer(self, src: str, dst: str, amount: int, execute_at: int) -> str:
        raise NotImplementedError

    def cancel_scheduled(self, transfer_id: str) -> bool:
        raise NotImplementedError

    def process(self, ts: int) -> int:
        raise NotImplementedError

    def merge_accounts(self, primary: str, secondary: str, ts: int) -> bool:
        raise NotImplementedError

    # -------------------------
    # Level 5: Enhancements
    # -------------------------
    def set_daily_limit(self, account_id: str, limit: int) -> bool:
        """
        Set a daily withdrawal limit for an account.
        Days are calculated as ts // 100 (each 100 ts units = 1 day).
        Returns True on success.
        Raises ValueError for invalid account or limit <= 0.
        """
        raise NotImplementedError

    def enable_overdraft(self, account_id: str, limit: int) -> bool:
        """
        Enable overdraft protection up to the specified limit.
        Allows balance to go negative down to -limit.
        Returns True on success.
        Raises ValueError for invalid account or limit <= 0.
        """
        raise NotImplementedError
