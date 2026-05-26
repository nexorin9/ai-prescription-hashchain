"""
数据模型：AI处方操作日志
"""
import json
from dataclasses import dataclass, asdict
from typing import List, Optional
from datetime import datetime


@dataclass
class OperationLog:
    """AI处方操作日志数据模型"""
    user_id: str
    action: str
    timestamp: str
    prescription_id: str
    doctor_id: str
    ai_confidence: float
    content_hash: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> 'OperationLog':
        return cls(
            user_id=data['user_id'],
            action=data['action'],
            timestamp=data['timestamp'],
            prescription_id=data['prescription_id'],
            doctor_id=data['doctor_id'],
            ai_confidence=float(data['ai_confidence']),
            content_hash=data.get('content_hash')
        )


def validate_log_entry(data: dict) -> tuple:
    """
    验证日志条目字段类型与必填
    返回: (is_valid, error_message)
    """
    required_fields = ['user_id', 'action', 'timestamp', 'prescription_id', 'doctor_id', 'ai_confidence']

    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"

    if not isinstance(data['user_id'], str) or not data['user_id']:
        return False, "user_id must be non-empty string"

    if not isinstance(data['action'], str) or not data['action']:
        return False, "action must be non-empty string"

    if not isinstance(data['timestamp'], str) or not data['timestamp']:
        return False, "timestamp must be non-empty string"

    if not isinstance(data['prescription_id'], str) or not data['prescription_id']:
        return False, "prescription_id must be non-empty string"

    if not isinstance(data['doctor_id'], str) or not data['doctor_id']:
        return False, "doctor_id must be non-empty string"

    try:
        confidence = float(data['ai_confidence'])
        if not (0.0 <= confidence <= 1.0):
            return False, "ai_confidence must be between 0.0 and 1.0"
    except (ValueError, TypeError):
        return False, "ai_confidence must be a number"

    return True, ""


def parse_jsonl(file_path: str) -> List[OperationLog]:
    """
    解析 JSONL 日志文件
    返回: OperationLog 列表
    """
    logs = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                is_valid, error = validate_log_entry(data)
                if is_valid:
                    logs.append(OperationLog.from_dict(data))
                else:
                    raise ValueError(f"Line {line_num}: {error}")
            except json.JSONDecodeError as e:
                raise ValueError(f"Line {line_num}: Invalid JSON - {e}")
    return logs