import io
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from ai_engine.extractor import _extract_text_lines_to_df, parse_tabular_file
from tracker.analytics import account_metrics
from tracker.models import BankAccount, CategoryRule, StatementFile, Transaction, UploadBatch


class TrackerModelAndAnalyticsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="investor_bob",
            email="bob@example.com",
            password="TestPassword@456",
            first_name="Bob",
        )
        self.client = Client()
        self.client.login(username="investor_bob", password="TestPassword@456")

        self.account = BankAccount.objects.create(
            user=self.user,
            bank_name="HDFC Bank",
            account_holder="Bob Builder",
            account_number="XXXX1234",
            display_account="HDFC - 1234",
            fingerprint="hdfc_1234_bob",
        )

        today = date.today()
        # Seed test transactions
        # Transaction 1: Opening inflow
        self.t1 = Transaction.objects.create(
            user=self.user,
            account=self.account,
            txn_date=today - timedelta(days=10),
            description="Client Advance / Tech Services",
            credit=Decimal("50000.00"),
            debit=Decimal("0.00"),
            balance=Decimal("150000.00"),
            category="Client Payment",
            confidence=0.98,
        )
        # Transaction 2: Operational expense
        self.t2 = Transaction.objects.create(
            user=self.user,
            account=self.account,
            txn_date=today - timedelta(days=5),
            description="AWS Cloud Server Hosting",
            credit=Decimal("0.00"),
            debit=Decimal("10000.00"),
            balance=Decimal("140000.00"),
            category="Software & SaaS",
            confidence=0.99,
        )
        # Transaction 3: ATM cash withdrawal
        self.t3 = Transaction.objects.create(
            user=self.user,
            account=self.account,
            txn_date=today - timedelta(days=2),
            description="ATM CASH WDL BANGALORE",
            credit=Decimal("0.00"),
            debit=Decimal("5000.00"),
            balance=Decimal("135000.00"),
            category="ATM / Cash Withdrawal",
            confidence=0.95,
        )

    def test_account_fingerprint_uniqueness(self):
        self.assertEqual(self.account.display_account, "HDFC - 1234")
        self.assertEqual(self.account.bank_name, "HDFC Bank")

    def test_account_metrics_aggregates(self):
        qs = Transaction.objects.filter(user=self.user)
        m = account_metrics(self.user, qs=qs)
        self.assertEqual(m["count"], 3)
        self.assertAlmostEqual(m["credit"], 50000.0)
        self.assertAlmostEqual(m["debit"], 150000.0 - 135000.0)  # 15,000 total debit
        self.assertAlmostEqual(m["net"], 35000.0)
        self.assertEqual(m["atm_cash_count"], 1)
        self.assertIn("executive_summary", m)

    def test_text_stream_extractor_fallback(self):
        raw_text = """
        01/03/2025 UPI/Swiggy Bangalore 450.00 0.00 14550.00
        02/03/2025 Client Invoice Payment 0.00 25000.00 39550.00
        """
        df = _extract_text_lines_to_df(raw_text)
        self.assertIsNotNone(df)
        self.assertEqual(len(df), 2)
        self.assertIn("Date", df.columns)
        self.assertIn("Description", df.columns)
        self.assertIn("Debit", df.columns)
        self.assertIn("Credit", df.columns)


class TrackerViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="analyst_alice",
            email="alice@example.com",
            password="SecurePass@123",
            first_name="Alice",
        )
        self.client = Client()
        self.client.login(username="analyst_alice", password="SecurePass@123")

        self.account = BankAccount.objects.create(
            user=self.user,
            bank_name="ICICI Bank",
            account_holder="Alice In Wonderland",
            account_number="ICICI-9988",
            display_account="ICICI - 9988",
            fingerprint="icici_9988_alice",
        )
        self.txn = Transaction.objects.create(
            user=self.user,
            account=self.account,
            txn_date=date.today(),
            description="ATM CASH WITHDRAWAL",
            debit=Decimal("4000.00"),
            credit=Decimal("0.00"),
            category="ATM / Cash Withdrawal",
            confidence=0.9,
        )

    def test_home_page_authenticated(self):
        resp = self.client.get(reverse("home"))
        self.assertEqual(resp.status_code, 200)

    def test_transactions_view(self):
        resp = self.client.get(reverse("transactions"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "ATM CASH WITHDRAWAL")

    def test_dashboard_view(self):
        resp = self.client.get(reverse("dashboard"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Overall analysis")
        self.assertContains(resp, "Total Balance (Net Position)")

    def test_dashboard_account_view(self):
        resp = self.client.get(reverse("dashboard_account", args=[self.account.id]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "ICICI Bank")

    def test_update_category_view(self):
        resp = self.client.post(
            reverse("update_category", args=[self.txn.id]),
            {"category": "Travel"},
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.txn.refresh_from_db()
        self.assertEqual(self.txn.category, "Travel")

    def test_add_manual_transaction_linked_to_cash(self):
        resp = self.client.post(
            reverse("add_manual_transaction"),
            {
                "parent_id": self.txn.id,
                "account_id": self.account.id,
                "description": "Taxi Fare Cash",
                "amount": "350.00",
                "txn_type": "debit",
                "category": "Travel",
                "txn_date": date.today().isoformat(),
                "notes": "Voucher #101",
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        child = Transaction.objects.get(description="Taxi Fare Cash")
        self.assertTrue(child.is_manual)
        self.assertEqual(child.parent_transaction, self.txn)
        self.assertEqual(child.debit, Decimal("350.00"))

    def test_chat_api_endpoint(self):
        resp = self.client.post(
            reverse("chat_api"),
            data='{"query": "What is my total spending this month?"}',
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data.get("status"), "ok")
        self.assertIn("reply", data)
        self.assertIn("speak", data)

    def test_tts_api_endpoint(self):
        resp = self.client.post(
            reverse("tts_api"),
            data='{"text": "Hello, your net balance is positive."}',
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 200)
