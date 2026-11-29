import concurrent.futures
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from app.audit import Audit
from app.privacy import redact
from app.rag import Retriever


class CoreTests(unittest.TestCase):
    def test_redaction(self):
        for identity in ['900101-14-5555', '900101145555', '900101 14 5555']:
            for phone in ['012-3456789', '+6012-3456789', '60123456789', '011-12345678', '+601112345678']:
                clean, types = redact(f'{identity} {phone} test@example.my')
                self.assertEqual(set(types), {'MYKAD', 'PHONE', 'EMAIL'})
                self.assertNotIn(identity, clean)
                self.assertNotIn(phone, clean)
                self.assertNotIn('test@example.my', clean)
                self.assertEqual(redact(clean)[0], clean)

    def test_chain_and_tampering(self):
        with tempfile.TemporaryDirectory() as folder:
            audit = Audit(Path(folder) / 'audit.db')
            self.assertTrue(audit.read()['chain']['valid'])
            audit.append({'redacted_prompt': '[MYKAD_REDACTED]', 'response': 'RM80'})
            audit.append({'response': 'Human review'})
            self.assertEqual(audit.read()['chain']['count'], 2)
            with audit.connect() as db:
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute("UPDATE events SET payload = '{}' WHERE seq = 1")
            with audit.connect() as db:
                db.execute('DROP TRIGGER no_update')
                db.execute("UPDATE events SET payload = '{}' WHERE seq = 1")
            self.assertFalse(audit.read()['chain']['valid'])
            with self.assertRaises(ValueError):
                audit.append({'response': 'Must fail closed'})

    def test_concurrent_append(self):
        with tempfile.TemporaryDirectory() as folder:
            audit = Audit(Path(folder) / 'audit.db')
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                list(pool.map(lambda i: audit.append({'number': i}), range(20)))
            self.assertEqual(audit.read()['chain']['count'], 20)
            self.assertTrue(audit.read()['chain']['valid'])

    def test_retrieval(self):
        retriever = Retriever(Path(__file__).resolve().parents[1] / 'data')
        for query in ['medical claim RM120', 'tuntutan perubatan resit', 'public chatbot data']:
            hits = retriever.search(query)
            self.assertTrue(hits)
            self.assertTrue(all('#' in hit['id'] and len(hit['sha256']) == 64 for hit in hits))

if __name__ == '__main__':
    unittest.main()
