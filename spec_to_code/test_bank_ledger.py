# test_bank_ledger.py
import os
import unittest

from bank_ledger import BankLedger


LEVEL = int(os.environ.get("LEVEL", "1"))


def entry(ts, kind, amount, other, ref, status):
    # Helper to build expected dicts
    return {
        "ts": ts,
        "kind": kind,
        "amount": amount,
        "other": other,
        "ref": ref,
        "status": status,
    }


class TestLevel1Basics(unittest.TestCase):
    def setUp(self):
        self.ledger = BankLedger()

    def test_create_account(self):
        self.assertTrue(self.ledger.create_account("A"))
        self.assertTrue(self.ledger.create_account("B"))
        self.assertFalse(self.ledger.create_account("A"))  # duplicate

    def test_deposit_and_balance(self):
        self.ledger.create_account("A")
        self.assertEqual(self.ledger.get_balance("A"), 0)

        bal = self.ledger.deposit("A", 50, ts=1)
        self.assertEqual(bal, 50)
        self.assertEqual(self.ledger.get_balance("A"), 50)

        bal = self.ledger.deposit("A", 70, ts=2)
        self.assertEqual(bal, 120)
        self.assertEqual(self.ledger.get_balance("A"), 120)

    def test_invalid_deposit(self):
        self.ledger.create_account("A")
        with self.assertRaises(ValueError):
            self.ledger.deposit("A", 0, ts=1)
        with self.assertRaises(ValueError):
            self.ledger.deposit("A", -10, ts=1)
        with self.assertRaises(ValueError):
            self.ledger.deposit("NOPE", 10, ts=1)

    def test_invalid_balance_lookup(self):
        with self.assertRaises(ValueError):
            self.ledger.get_balance("MISSING")

    def test_withdraw_success(self):
        self.ledger.create_account("A")
        self.ledger.deposit("A", 100, ts=1)

        bal = self.ledger.withdraw("A", 30, ts=2)
        self.assertEqual(bal, 70)
        self.assertEqual(self.ledger.get_balance("A"), 70)

        bal = self.ledger.withdraw("A", 20, ts=3)
        self.assertEqual(bal, 50)
        self.assertEqual(self.ledger.get_balance("A"), 50)

    def test_withdraw_insufficient_funds(self):
        self.ledger.create_account("A")
        self.ledger.deposit("A", 50, ts=1)

        # Try to withdraw more than balance
        result = self.ledger.withdraw("A", 100, ts=2)
        self.assertEqual(result, -1)  # indicates failure
        self.assertEqual(self.ledger.get_balance("A"), 50)  # unchanged

    def test_withdraw_invalid_inputs(self):
        self.ledger.create_account("A")
        self.ledger.deposit("A", 100, ts=1)

        with self.assertRaises(ValueError):
            self.ledger.withdraw("A", 0, ts=2)
        with self.assertRaises(ValueError):
            self.ledger.withdraw("A", -10, ts=2)
        with self.assertRaises(ValueError):
            self.ledger.withdraw("MISSING", 10, ts=2)


@unittest.skipIf(LEVEL < 2, "Level 2+ locked (set LEVEL=2)")
class TestLevel2TransfersAndCounts(unittest.TestCase):
    def setUp(self):
        self.ledger = BankLedger()
        self.ledger.create_account("A")
        self.ledger.create_account("B")
        self.ledger.create_account("C")
        self.ledger.deposit("A", 100, ts=1)

    def test_transfer_success(self):
        ok = self.ledger.transfer("A", "B", 30, ts=2)
        self.assertTrue(ok)
        self.assertEqual(self.ledger.get_balance("A"), 70)
        self.assertEqual(self.ledger.get_balance("B"), 30)

        # transaction counts count successful ledger events recorded per account
        self.assertEqual(self.ledger.get_transaction_count("A"), 2)  # deposit + transfer_out
        self.assertEqual(self.ledger.get_transaction_count("B"), 1)  # transfer_in
        self.assertEqual(self.ledger.get_transaction_count("C"), 0)

    def test_transfer_atomicity_insufficient_funds(self):
        # A has 100, try to send 200 => should fail, no changes
        ok = self.ledger.transfer("A", "B", 200, ts=2)
        self.assertFalse(ok)
        self.assertEqual(self.ledger.get_balance("A"), 100)
        self.assertEqual(self.ledger.get_balance("B"), 0)

        # counts unchanged (only the deposit)
        self.assertEqual(self.ledger.get_transaction_count("A"), 1)
        self.assertEqual(self.ledger.get_transaction_count("B"), 0)

    def test_transfer_invalid_inputs(self):
        with self.assertRaises(ValueError):
            self.ledger.transfer("A", "B", 0, ts=2)
        with self.assertRaises(ValueError):
            self.ledger.transfer("A", "B", -5, ts=2)
        with self.assertRaises(ValueError):
            self.ledger.transfer("A", "MISSING", 10, ts=2)
        with self.assertRaises(ValueError):
            self.ledger.transfer("MISSING", "B", 10, ts=2)

        # still only deposit exists
        self.assertEqual(self.ledger.get_balance("A"), 100)
        self.assertEqual(self.ledger.get_balance("B"), 0)
        self.assertEqual(self.ledger.get_transaction_count("A"), 1)


@unittest.skipIf(LEVEL < 3, "Level 3+ locked (set LEVEL=3)")
class TestLevel3HistoryAndTopSpenders(unittest.TestCase):
    def setUp(self):
        self.ledger = BankLedger()
        for acc in ["A", "B", "C"]:
            self.ledger.create_account(acc)

        self.ledger.deposit("A", 200, ts=1)           # A: deposit 200
        self.ledger.deposit("B", 100, ts=1)           # B: deposit 100
        self.ledger.deposit("C", 150, ts=1)           # C: deposit 150

        self.ledger.withdraw("A", 50, ts=2)           # A withdraws 50
        self.ledger.withdraw("A", 30, ts=3)           # A withdraws 30 (total: 80)
        self.ledger.withdraw("C", 25, ts=4)           # C withdraws 25
        self.ledger.transfer("B", "A", 20, ts=5)      # B transfers 20 to A (not spending)

        # failed withdraw (insufficient funds): no history entry
        result = self.ledger.withdraw("B", 999, ts=6)
        self.assertEqual(result, -1)

    def test_history_shape_and_sorting(self):
        hist_a = self.ledger.get_history("A")
        self.assertEqual(
            hist_a,
            [
                entry(1, "deposit", 200, None, None, "success"),
                entry(2, "withdraw", 50, None, None, "success"),
                entry(3, "withdraw", 30, None, None, "success"),
                entry(5, "transfer_in", 20, "B", None, "success"),
            ],
        )

        hist_b = self.ledger.get_history("B")
        self.assertEqual(
            hist_b,
            [
                entry(1, "deposit", 100, None, None, "success"),
                entry(5, "transfer_out", 20, "A", None, "success"),
            ],
        )

        hist_c = self.ledger.get_history("C")
        self.assertEqual(
            hist_c,
            [
                entry(1, "deposit", 150, None, None, "success"),
                entry(4, "withdraw", 25, None, None, "success"),
            ],
        )

    def test_history_range_query_inclusive(self):
        # Only ts in [2,4]
        hist_a = self.ledger.get_history("A", start_ts=2, end_ts=4)
        self.assertEqual(
            hist_a,
            [
                entry(2, "withdraw", 50, None, None, "success"),
                entry(3, "withdraw", 30, None, None, "success"),
            ],
        )
        hist_c = self.ledger.get_history("C", start_ts=4, end_ts=4)
        self.assertEqual(hist_c, [entry(4, "withdraw", 25, None, None, "success")])

    def test_top_spenders(self):
        """
        Top spenders are ranked by total WITHDRAW amounts (not transfers).
        Spend totals: A withdrew 80 (50+30), C withdrew 25, B withdrew 0
        """
        self.assertEqual(self.ledger.top_spenders(2), ["A", "C"])
        self.assertEqual(self.ledger.top_spenders(10), ["A", "C", "B"])

    def test_top_spenders_with_time_range(self):
        """Test top_spenders with time range filter."""
        # In range [3,4]: A withdrew 30 at ts=3, C withdrew 25 at ts=4
        self.assertEqual(self.ledger.top_spenders(3, start_ts=3, end_ts=4), ["A", "C", "B"])

        # In range [4,4]: only C withdrew 25
        self.assertEqual(self.ledger.top_spenders(3, start_ts=4, end_ts=4), ["C", "A", "B"])

        # In range [2,2]: only A withdrew 50
        self.assertEqual(self.ledger.top_spenders(2, start_ts=2, end_ts=2), ["A", "C"])

    def test_top_spenders_tiebreaker(self):
        """When amounts are equal, sort alphabetically by account_id."""
        ledger2 = BankLedger()
        for acc in ["X", "Y", "Z"]:
            ledger2.create_account(acc)
            ledger2.deposit(acc, 100, ts=1)
            ledger2.withdraw(acc, 50, ts=2)  # all withdraw same amount

        # All tied at 50, should be alphabetical: X, Y, Z
        self.assertEqual(ledger2.top_spenders(3), ["X", "Y", "Z"])


@unittest.skipIf(LEVEL < 4, "Level 4 locked (set LEVEL=4)")
class TestLevel4ScheduledAndMerging(unittest.TestCase):
    def setUp(self):
        self.ledger = BankLedger()
        for acc in ["A", "B", "C"]:
            self.ledger.create_account(acc)
        self.ledger.deposit("A", 100, ts=1)
        self.ledger.deposit("B", 5, ts=1)

    def test_scheduling_and_process_order(self):
        t1 = self.ledger.schedule_transfer("A", "B", 40, execute_at=10)
        t2 = self.ledger.schedule_transfer("A", "C", 15, execute_at=8)
        t3 = self.ledger.schedule_transfer("B", "C", 3, execute_at=8)

        self.assertEqual(t1, "T1")
        self.assertEqual(t2, "T2")
        self.assertEqual(t3, "T3")

        # nothing executes until process
        self.assertEqual(self.ledger.get_balance("B"), 5)
        ran = self.ledger.process(7)
        self.assertEqual(ran, 0)

        # at ts=8, execute t2 then t3 (same execute_at, creation order)
        ran = self.ledger.process(8)
        self.assertEqual(ran, 2)
        # A: -15, B: -3, C: +18
        self.assertEqual(self.ledger.get_balance("A"), 85)
        self.assertEqual(self.ledger.get_balance("B"), 2)
        self.assertEqual(self.ledger.get_balance("C"), 18)

        # at ts=10, execute t1
        ran = self.ledger.process(10)
        self.assertEqual(ran, 1)
        self.assertEqual(self.ledger.get_balance("A"), 45)
        self.assertEqual(self.ledger.get_balance("B"), 42)

        # processing again doesn't re-run
        ran = self.ledger.process(100)
        self.assertEqual(ran, 0)

        # history includes scheduled entries with refs
        hist_a = self.ledger.get_history("A")
        self.assertIn(entry(8, "scheduled_out", 15, "C", "T2", "success"), hist_a)
        self.assertIn(entry(10, "scheduled_out", 40, "B", "T1", "success"), hist_a)

        hist_c = self.ledger.get_history("C")
        self.assertIn(entry(8, "scheduled_in", 15, "A", "T2", "success"), hist_c)
        self.assertIn(entry(8, "scheduled_in", 3, "B", "T3", "success"), hist_c)

    def test_scheduled_fail_insufficient_funds_records_failed_out(self):
        # B has 5; schedule 999 out -> should fail at execution, no changes to C
        t1 = self.ledger.schedule_transfer("B", "C", 999, execute_at=2)
        ran = self.ledger.process(2)
        self.assertEqual(ran, 0)
        self.assertEqual(self.ledger.get_balance("B"), 5)
        self.assertEqual(self.ledger.get_balance("C"), 0)

        hist_b = self.ledger.get_history("B")
        self.assertIn(entry(2, "scheduled_out", 999, "C", t1, "failed"), hist_b)
        hist_c = self.ledger.get_history("C")
        self.assertEqual(hist_c, [])  # no incoming entry on failure

    def test_cancel_scheduled(self):
        t1 = self.ledger.schedule_transfer("A", "B", 10, execute_at=5)
        self.assertTrue(self.ledger.cancel_scheduled(t1))
        self.assertFalse(self.ledger.cancel_scheduled(t1))  # already canceled
        ran = self.ledger.process(5)
        self.assertEqual(ran, 0)
        self.assertEqual(self.ledger.get_balance("A"), 100)
        self.assertEqual(self.ledger.get_balance("B"), 5)

    def test_merge_redirects_pending_scheduled(self):
        # pending scheduled to B, then merge B into C => should redirect destination to C
        t1 = self.ledger.schedule_transfer("A", "B", 20, execute_at=10)
        ok = self.ledger.merge_accounts("C", "B", ts=6)
        self.assertTrue(ok)

        # B is now alias of C
        self.assertEqual(self.ledger.get_balance("B"), self.ledger.get_balance("C"))

        # B's 5 moved into C at merge
        self.assertEqual(self.ledger.get_balance("C"), 5)
        self.assertEqual(self.ledger.get_balance("A"), 100)

        # execute at 10 => money should go to C (not B separately)
        ran = self.ledger.process(10)
        self.assertEqual(ran, 1)
        self.assertEqual(self.ledger.get_balance("A"), 80)
        self.assertEqual(self.ledger.get_balance("C"), 25)
        self.assertEqual(self.ledger.get_balance("B"), 25)  # alias

        hist_a = self.ledger.get_history("A")
        self.assertIn(entry(10, "scheduled_out", 20, "C", t1, "success"), hist_a)

        hist_c = self.ledger.get_history("C")
        self.assertIn(entry(6, "merge_in", 5, "B", None, "success"), hist_c)
        self.assertIn(entry(10, "scheduled_in", 20, "A", t1, "success"), hist_c)

    def test_merge_can_cancel_self_transfer_after_redirect(self):
        # schedule B -> A, then merge B into A => becomes A -> A and must be canceled (no execution)
        t1 = self.ledger.schedule_transfer("B", "A", 1, execute_at=9)
        ok = self.ledger.merge_accounts("A", "B", ts=2)
        self.assertTrue(ok)

        # processing should do nothing for t1
        ran = self.ledger.process(9)
        self.assertEqual(ran, 0)
        self.assertEqual(self.ledger.get_balance("A"), 105)  # A had 100, merged B's 5
        self.assertEqual(self.ledger.get_balance("B"), 105)  # alias


@unittest.skipIf(LEVEL < 5, "Level 5 locked (set LEVEL=5)")
class TestLevel5Enhancements(unittest.TestCase):
    """
    Level 5: Advanced features - Daily Limits and Overdraft Protection
    """

    def setUp(self):
        self.ledger = BankLedger()

    # -------------------------
    # Daily Withdraw Limits
    # -------------------------
    def test_set_daily_limit(self):
        """Accounts can have a daily withdrawal limit set."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 1000, ts=1)

        # Set daily limit of 200
        self.assertTrue(self.ledger.set_daily_limit("A", 200))

        # Invalid inputs
        with self.assertRaises(ValueError):
            self.ledger.set_daily_limit("MISSING", 100)
        with self.assertRaises(ValueError):
            self.ledger.set_daily_limit("A", -50)

    def test_daily_limit_enforcement(self):
        """Withdrawals are blocked if they exceed daily limit."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 1000, ts=1)
        self.ledger.set_daily_limit("A", 200)

        # Day 1 (ts 100-199): withdraw 150, then try 100 more (exceeds limit)
        bal = self.ledger.withdraw("A", 150, ts=100)
        self.assertEqual(bal, 850)

        # This would bring daily total to 250 > 200 limit
        result = self.ledger.withdraw("A", 100, ts=150)
        self.assertEqual(result, -1)  # blocked
        self.assertEqual(self.ledger.get_balance("A"), 850)  # unchanged

        # Withdraw remaining 50 allowed for the day
        bal = self.ledger.withdraw("A", 50, ts=160)
        self.assertEqual(bal, 800)

    def test_daily_limit_resets_next_day(self):
        """Daily limit resets at the start of a new day."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 1000, ts=1)
        self.ledger.set_daily_limit("A", 200)

        # Day 1: withdraw full limit
        self.ledger.withdraw("A", 200, ts=100)
        self.assertEqual(self.ledger.get_balance("A"), 800)

        # Day 1: can't withdraw more
        result = self.ledger.withdraw("A", 50, ts=150)
        self.assertEqual(result, -1)

        # Day 2 (ts 200+): limit resets, can withdraw again
        # Assume days are 100 ts units (configurable via get_day(ts) -> ts // 100)
        bal = self.ledger.withdraw("A", 200, ts=200)
        self.assertEqual(bal, 600)

    def test_no_limit_by_default(self):
        """Accounts without limits can withdraw any amount."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 10000, ts=1)

        # No limit set, can withdraw large amounts
        bal = self.ledger.withdraw("A", 5000, ts=100)
        self.assertEqual(bal, 5000)

    # -------------------------
    # Overdraft Protection
    # -------------------------
    def test_enable_overdraft(self):
        """Accounts can enable overdraft with a limit."""
        self.ledger.create_account("A")

        # Enable overdraft up to -500
        self.assertTrue(self.ledger.enable_overdraft("A", 500))

        # Invalid inputs
        with self.assertRaises(ValueError):
            self.ledger.enable_overdraft("MISSING", 100)
        with self.assertRaises(ValueError):
            self.ledger.enable_overdraft("A", -100)  # limit must be positive

    def test_overdraft_allows_negative_balance(self):
        """With overdraft enabled, balance can go negative up to limit."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 100, ts=1)
        self.ledger.enable_overdraft("A", 200)  # can go to -200

        # Withdraw 250 (100 balance + 150 overdraft)
        bal = self.ledger.withdraw("A", 250, ts=2)
        self.assertEqual(bal, -150)
        self.assertEqual(self.ledger.get_balance("A"), -150)

        # Withdraw 50 more (brings to -200, the limit)
        bal = self.ledger.withdraw("A", 50, ts=3)
        self.assertEqual(bal, -200)

        # Can't exceed overdraft limit
        result = self.ledger.withdraw("A", 1, ts=4)
        self.assertEqual(result, -1)
        self.assertEqual(self.ledger.get_balance("A"), -200)

    def test_overdraft_history_entries(self):
        """Overdraft withdrawals are recorded with status indicating overdraft."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 50, ts=1)
        self.ledger.enable_overdraft("A", 100)

        self.ledger.withdraw("A", 100, ts=2)  # goes to -50 (overdraft)

        hist = self.ledger.get_history("A")
        self.assertEqual(
            hist,
            [
                entry(1, "deposit", 50, None, None, "success"),
                entry(2, "withdraw", 100, None, None, "overdraft"),  # special status
            ],
        )

    def test_transfer_respects_overdraft(self):
        """Transfers can use overdraft if enabled on source account."""
        self.ledger.create_account("A")
        self.ledger.create_account("B")
        self.ledger.deposit("A", 50, ts=1)
        self.ledger.enable_overdraft("A", 100)

        # Transfer 100 from A to B (uses 50 overdraft)
        ok = self.ledger.transfer("A", "B", 100, ts=2)
        self.assertTrue(ok)
        self.assertEqual(self.ledger.get_balance("A"), -50)
        self.assertEqual(self.ledger.get_balance("B"), 100)

    def test_no_overdraft_by_default(self):
        """Without overdraft, can't go negative."""
        self.ledger.create_account("A")
        self.ledger.deposit("A", 100, ts=1)

        result = self.ledger.withdraw("A", 150, ts=2)
        self.assertEqual(result, -1)
        self.assertEqual(self.ledger.get_balance("A"), 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
