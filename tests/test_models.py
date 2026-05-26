"""
单元测试：数据模型与验证
"""
import pytest
import json
import os
from src.models import (
    OperationLog,
    validate_log_entry,
    parse_jsonl
)


class TestOperationLog:
    def test_from_dict(self):
        data = {
            'user_id': 'user001',
            'action': 'ai_suggest',
            'timestamp': '2026-05-27T10:00:00',
            'prescription_id': 'RX001',
            'doctor_id': 'DOC001',
            'ai_confidence': 0.85
        }
        log = OperationLog.from_dict(data)
        assert log.user_id == 'user001'
        assert log.action == 'ai_suggest'
        assert log.prescription_id == 'RX001'
        assert log.ai_confidence == 0.85

    def test_to_dict(self):
        log = OperationLog(
            user_id='user001',
            action='ai_suggest',
            timestamp='2026-05-27T10:00:00',
            prescription_id='RX001',
            doctor_id='DOC001',
            ai_confidence=0.85
        )
        d = log.to_dict()
        assert d['user_id'] == 'user001'
        assert d['ai_confidence'] == 0.85


class TestValidateLogEntry:
    def test_valid_entry(self):
        data = {
            'user_id': 'user001',
            'action': 'ai_suggest',
            'timestamp': '2026-05-27T10:00:00',
            'prescription_id': 'RX001',
            'doctor_id': 'DOC001',
            'ai_confidence': 0.85
        }
        is_valid, error = validate_log_entry(data)
        assert is_valid is True
        assert error == ""

    def test_missing_user_id(self):
        data = {
            'action': 'ai_suggest',
            'timestamp': '2026-05-27T10:00:00',
            'prescription_id': 'RX001',
            'doctor_id': 'DOC001',
            'ai_confidence': 0.85
        }
        is_valid, error = validate_log_entry(data)
        assert is_valid is False
        assert "user_id" in error

    def test_invalid_confidence_range(self):
        data = {
            'user_id': 'user001',
            'action': 'ai_suggest',
            'timestamp': '2026-05-27T10:00:00',
            'prescription_id': 'RX001',
            'doctor_id': 'DOC001',
            'ai_confidence': 1.5
        }
        is_valid, error = validate_log_entry(data)
        assert is_valid is False
        assert "0.0" in error or "1.0" in error

    def test_invalid_confidence_type(self):
        data = {
            'user_id': 'user001',
            'action': 'ai_suggest',
            'timestamp': '2026-05-27T10:00:00',
            'prescription_id': 'RX001',
            'doctor_id': 'DOC001',
            'ai_confidence': 'high'
        }
        is_valid, error = validate_log_entry(data)
        assert is_valid is False
        assert "number" in error


class TestParseJsonl:
    def test_parse_valid_jsonl(self, tmp_path):
        jsonl_file = tmp_path / "test.jsonl"
        jsonl_file.write_text(
            '{"user_id":"u1","action":"ai_suggest","timestamp":"2026-05-27T10:00:00","prescription_id":"RX001","doctor_id":"DOC001","ai_confidence":0.85}\n'
            '{"user_id":"u2","action":"manual_confirm","timestamp":"2026-05-27T10:05:00","prescription_id":"RX002","doctor_id":"DOC002","ai_confidence":0.72}\n'
        )
        logs = parse_jsonl(str(jsonl_file))
        assert len(logs) == 2
        assert logs[0].user_id == 'u1'
        assert logs[1].action == 'manual_confirm'

    def test_parse_empty_file(self, tmp_path):
        jsonl_file = tmp_path / "empty.jsonl"
        jsonl_file.write_text('')
        logs = parse_jsonl(str(jsonl_file))
        assert len(logs) == 0

    def test_parse_invalid_json(self, tmp_path):
        jsonl_file = tmp_path / "invalid.jsonl"
        jsonl_file.write_text('{"user_id":"u1","action":"ai_suggest"}\n')
        with pytest.raises(ValueError) as exc:
            parse_jsonl(str(jsonl_file))
        assert "Missing required field" in str(exc.value) or "Invalid JSON" in str(exc.value)