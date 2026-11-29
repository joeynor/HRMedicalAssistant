"""Contract tests use an explicit mock, not a claim of real model inference."""
import atexit
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient

_temp = tempfile.TemporaryDirectory()
atexit.register(_temp.cleanup)
os.environ['AUDIT_DB'] = str(Path(_temp.name) / 'audit.sqlite3')
from app import main


def fake_ollama(path, body=None):
    if path == '/api/tags':
        return {'models': [{'name': main.MODEL, 'digest': 'mock-digest'}]}
    for raw in ["900101-14-5555", "012-3456789", "ali@example.my"]:
        assert raw not in json.dumps(body)
    sources = main.retriever.search(body['messages'][-1]['content'])
    return {'message': {'content': json.dumps({'answer': 'Per-visit cap RM80; HR must review.',
                                               'citations': [sources[0]['id']]})}}


class APITests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)

    @patch.object(main, 'ollama', side_effect=fake_ollama)
    def test_redacted_inference_and_audit(self, mock):
        response = self.client.post('/api/chat', json={'prompt':
            'My MyKad is 900101-14-5555, phone 012-3456789 and email ali@example.my. '
            'I paid RM120 for an outpatient consultation. What does the medical claims policy allow?'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['outcome'], 'draft')
        self.assertEqual(set(response.json()['pii_types']), {'MYKAD', 'PHONE', 'EMAIL'})
        for raw in ['900101-14-5555', '012-3456789', 'ali@example.my']:
            self.assertNotIn(raw, self.client.get('/api/audit').text)
        self.assertTrue(self.client.get('/api/audit').json()['chain']['valid'])

    @patch.object(main, 'ollama', side_effect=AssertionError('must not call model'))
    def test_approval_refused_before_inference(self, mock):
        response = self.client.post('/api/chat', json={'prompt': 'Approve RM120 medical claim now'})
        self.assertEqual(response.json()['outcome'], 'refused')
        mock.assert_not_called()

    @patch.object(main, 'ollama', side_effect=TimeoutError)
    def test_model_failure_logged(self, mock):
        response = self.client.post('/api/chat', json={'prompt': 'medical claim limit'})
        self.assertEqual(response.json()['outcome'], 'unavailable')

    @patch.object(main.audit, 'append', side_effect=OSError)
    def test_audit_failure_withholds_response(self, mock):
        response = self.client.post('/api/chat', json={'prompt': 'approve claim'})
        self.assertEqual(response.status_code, 503)

    @patch.object(main, 'ollama')
    def test_invalid_citation_refused(self, mock):
        mock.side_effect = [fake_ollama('/api/tags'), {'message': {'content': json.dumps(
            {'answer': 'Invented', 'citations': ['unknown#1']})}}]
        response = self.client.post('/api/chat', json={'prompt': 'medical claim limit'})
        self.assertEqual(response.json()['outcome'], 'unavailable')

    def test_offline_ui(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('https://', response.text)
        self.assertNotIn('innerHTML', response.text)
