#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
命令回显验证基类和示例类
"""

import re
import os
from typing import Dict, List, Any, Optional

try:
    import textfsm
except ImportError:
    textfsm = None


class CommandVerifyBase:
    """命令回显验证基类"""
    
    TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'templates')
    
    def __init__(self):
        self.template_name = None
        self.parsed_data = []
        self.raw_output = ""
    
    def parse_output(self, output: str) -> List[Dict[str, Any]]:
        """使用TextFSM模板解析命令输出"""
        self.raw_output = output
        if not self.template_name:
            raise ValueError("Template name not set")
        
        template_path = os.path.join(self.TEMPLATE_DIR, self.template_name)
        
        if textfsm is None:
            return self._fallback_parse(output)
        
        try:
            with open(template_path, 'r') as f:
                template = textfsm.TextFSM(f)
                result = template.ParseText(output)
                headers = template.header
                self.parsed_data = [dict(zip(headers, row)) for row in result]
                return self.parsed_data
        except FileNotFoundError:
            return self._fallback_parse(output)
    
    def _fallback_parse(self, output: str) -> List[Dict[str, Any]]:
        """备用解析方法，子类可重写"""
        return []
    
    def verify_field(self, field_name: str, expected_value: Any, 
                     record_index: int = 0) -> bool:
        """验证指定字段的值"""
        if not self.parsed_data:
            return False
        if record_index >= len(self.parsed_data):
            return False
        
        actual_value = self.parsed_data[record_index].get(field_name)
        return str(actual_value) == str(expected_value)
    
    def get_field_value(self, field_name: str, record_index: int = 0) -> Any:
        """获取指定字段的值"""
        if not self.parsed_data or record_index >= len(self.parsed_data):
            return None
        return self.parsed_data[record_index].get(field_name)
    
    def verify_all_fields(self, expected_values: Dict[str, Any], 
                          record_index: int = 0) -> Dict[str, bool]:
        """验证多个字段的值"""
        results = {}
        for field_name, expected_value in expected_values.items():
            results[field_name] = self.verify_field(field_name, expected_value, record_index)
        return results


class VerifyShowBfdLocationBoard(CommandVerifyBase):
    """验证 show bfd location-board 命令回显"""
    
    def __init__(self):
        super().__init__()
        self.template_name = "show_bfd_location_board.textfsm"
    
    def _fallback_parse(self, output: str) -> List[Dict[str, Any]]:
        """备用解析方法 - 使用正则表达式解析"""
        self.parsed_data = []
        lines = output.strip().split('\n')
        
        data_section = False
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('Name') and 'MaxNum' in line:
                data_section = True
                continue
            
            if data_section:
                match = re.match(
                    r'^(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\S+)$',
                    line
                )
                if match:
                    self.parsed_data.append({
                        'BoardName': match.group(1),
                        'MaxNum': match.group(2),
                        'TotalNum': match.group(3),
                        'WorkingNum': match.group(4),
                        'StandbyNum': match.group(5),
                        'Capability': match.group(6)
                    })
        
        return self.parsed_data
    
    def verify_board_name(self, expected: str, record_index: int = 0) -> bool:
        """验证BoardName字段"""
        return self.verify_field('BoardName', expected, record_index)
    
    def verify_max_num(self, expected: str, record_index: int = 0) -> bool:
        """验证MaxNum字段"""
        return self.verify_field('MaxNum', expected, record_index)
    
    def verify_total_num(self, expected: str, record_index: int = 0) -> bool:
        """验证TotalNum字段"""
        return self.verify_field('TotalNum', expected, record_index)
    
    def verify_working_num(self, expected: str, record_index: int = 0) -> bool:
        """验证WorkingNum字段"""
        return self.verify_field('WorkingNum', expected, record_index)
    
    def verify_standby_num(self, expected: str, record_index: int = 0) -> bool:
        """验证StandbyNum字段"""
        return self.verify_field('StandbyNum', expected, record_index)
    
    def verify_capability(self, expected: str, record_index: int = 0) -> bool:
        """验证Capability字段"""
        return self.verify_field('Capability', expected, record_index)
    
    def get_board_name(self, record_index: int = 0) -> Optional[str]:
        """获取BoardName字段值"""
        return self.get_field_value('BoardName', record_index)
    
    def get_max_num(self, record_index: int = 0) -> Optional[str]:
        """获取MaxNum字段值"""
        return self.get_field_value('MaxNum', record_index)
    
    def get_total_num(self, record_index: int = 0) -> Optional[str]:
        """获取TotalNum字段值"""
        return self.get_field_value('TotalNum', record_index)
    
    def get_working_num(self, record_index: int = 0) -> Optional[str]:
        """获取WorkingNum字段值"""
        return self.get_field_value('WorkingNum', record_index)
    
    def get_standby_num(self, record_index: int = 0) -> Optional[str]:
        """获取StandbyNum字段值"""
        return self.get_field_value('StandbyNum', record_index)
    
    def get_capability(self, record_index: int = 0) -> Optional[str]:
        """获取Capability字段值"""
        return self.get_field_value('Capability', record_index)
