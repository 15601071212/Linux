#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
BFD Location Board 回显验证关键字库
为Robot Framework提供验证 show bfd location-board 命令回显的关键字
"""

from robot.api.deco import keyword, library
from robot.api import logger
from typing import Dict, List, Any, Optional

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from command_verify_demo import VerifyShowBfdLocationBoard


@library(scope='GLOBAL', version='1.0.0')
class BfdLocationBoardVerifyNew:
    """
    BFD Location Board 回显验证关键字库
    
    提供解析和验证 show bfd location-board 命令输出的关键字
    """
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'
    
    def __init__(self):
        self._verifier = VerifyShowBfdLocationBoard()
    
    @keyword("解析BFD Location Board回显")
    def parse_bfd_location_board_output(self, output: str) -> List[Dict[str, Any]]:
        """
        解析 show bfd location-board 命令的输出
        
        Arguments:
            output: 命令输出文本
            
        Returns:
            解析后的数据列表
            
        Example:
            | ${result}= | 解析BFD Location Board回显 | ${output} |
        """
        result = self._verifier.parse_output(output)
        logger.info(f"解析到 {len(result)} 条记录")
        for i, record in enumerate(result):
            logger.info(f"记录 {i}: {record}")
        return result
    
    @keyword("验证BoardName")
    def verify_board_name(self, expected: str, record_index: int = 0) -> bool:
        """
        验证BoardName字段值
        
        Arguments:
            expected: 期望的BoardName值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证BoardName | PFU-0/6 |
        """
        result = self._verifier.verify_board_name(expected, int(record_index))
        actual = self._verifier.get_board_name(int(record_index))
        if result:
            logger.info(f"BoardName验证通过: {actual}")
        else:
            logger.warn(f"BoardName验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("验证MaxNum")
    def verify_max_num(self, expected: str, record_index: int = 0) -> bool:
        """
        验证MaxNum字段值
        
        Arguments:
            expected: 期望的MaxNum值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证MaxNum | 4000 |
        """
        result = self._verifier.verify_max_num(expected, int(record_index))
        actual = self._verifier.get_max_num(int(record_index))
        if result:
            logger.info(f"MaxNum验证通过: {actual}")
        else:
            logger.warn(f"MaxNum验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("验证TotalNum")
    def verify_total_num(self, expected: str, record_index: int = 0) -> bool:
        """
        验证TotalNum字段值
        
        Arguments:
            expected: 期望的TotalNum值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证TotalNum | 0 |
        """
        result = self._verifier.verify_total_num(expected, int(record_index))
        actual = self._verifier.get_total_num(int(record_index))
        if result:
            logger.info(f"TotalNum验证通过: {actual}")
        else:
            logger.warn(f"TotalNum验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("验证WorkingNum")
    def verify_working_num(self, expected: str, record_index: int = 0) -> bool:
        """
        验证WorkingNum字段值
        
        Arguments:
            expected: 期望的WorkingNum值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证WorkingNum | 0 |
        """
        result = self._verifier.verify_working_num(expected, int(record_index))
        actual = self._verifier.get_working_num(int(record_index))
        if result:
            logger.info(f"WorkingNum验证通过: {actual}")
        else:
            logger.warn(f"WorkingNum验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("验证StandbyNum")
    def verify_standby_num(self, expected: str, record_index: int = 0) -> bool:
        """
        验证StandbyNum字段值
        
        Arguments:
            expected: 期望的StandbyNum值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证StandbyNum | 0 |
        """
        result = self._verifier.verify_standby_num(expected, int(record_index))
        actual = self._verifier.get_standby_num(int(record_index))
        if result:
            logger.info(f"StandbyNum验证通过: {actual}")
        else:
            logger.warn(f"StandbyNum验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("验证Capability")
    def verify_capability(self, expected: str, record_index: int = 0) -> bool:
        """
        验证Capability字段值
        
        Arguments:
            expected: 期望的Capability值
            record_index: 记录索引，默认为0
            
        Returns:
            验证是否通过
            
        Example:
            | ${result}= | 验证Capability | MASTER_SLAVE |
        """
        result = self._verifier.verify_capability(expected, int(record_index))
        actual = self._verifier.get_capability(int(record_index))
        if result:
            logger.info(f"Capability验证通过: {actual}")
        else:
            logger.warn(f"Capability验证失败: 期望={expected}, 实际={actual}")
        return result
    
    @keyword("获取BoardName")
    def get_board_name(self, record_index: int = 0) -> Optional[str]:
        """
        获取BoardName字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            BoardName字段值
            
        Example:
            | ${value}= | 获取BoardName |
        """
        return self._verifier.get_board_name(int(record_index))
    
    @keyword("获取MaxNum")
    def get_max_num(self, record_index: int = 0) -> Optional[str]:
        """
        获取MaxNum字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            MaxNum字段值
            
        Example:
            | ${value}= | 获取MaxNum |
        """
        return self._verifier.get_max_num(int(record_index))
    
    @keyword("获取TotalNum")
    def get_total_num(self, record_index: int = 0) -> Optional[str]:
        """
        获取TotalNum字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            TotalNum字段值
            
        Example:
            | ${value}= | 获取TotalNum |
        """
        return self._verifier.get_total_num(int(record_index))
    
    @keyword("获取WorkingNum")
    def get_working_num(self, record_index: int = 0) -> Optional[str]:
        """
        获取WorkingNum字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            WorkingNum字段值
            
        Example:
            | ${value}= | 获取WorkingNum |
        """
        return self._verifier.get_working_num(int(record_index))
    
    @keyword("获取StandbyNum")
    def get_standby_num(self, record_index: int = 0) -> Optional[str]:
        """
        获取StandbyNum字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            StandbyNum字段值
            
        Example:
            | ${value}= | 获取StandbyNum |
        """
        return self._verifier.get_standby_num(int(record_index))
    
    @keyword("获取Capability")
    def get_capability(self, record_index: int = 0) -> Optional[str]:
        """
        获取Capability字段值
        
        Arguments:
            record_index: 记录索引，默认为0
            
        Returns:
            Capability字段值
            
        Example:
            | ${value}= | 获取Capability |
        """
        return self._verifier.get_capability(int(record_index))
    
    @keyword("验证BFD Location Board所有字段")
    def verify_all_bfd_location_board_fields(
        self,
        board_name: str = None,
        max_num: str = None,
        total_num: str = None,
        working_num: str = None,
        standby_num: str = None,
        capability: str = None,
        record_index: int = 0
    ) -> bool:
        """
        验证BFD Location Board的多个字段
        
        Arguments:
            board_name: 期望的BoardName值（可选）
            max_num: 期望的MaxNum值（可选）
            total_num: 期望的TotalNum值（可选）
            working_num: 期望的WorkingNum值（可选）
            standby_num: 期望的StandbyNum值（可选）
            capability: 期望的Capability值（可选）
            record_index: 记录索引，默认为0
            
        Returns:
            所有指定字段验证是否都通过
            
        Example:
            | ${result}= | 验证BFD Location Board所有字段 | board_name=PFU-0/6 | max_num=4000 |
        """
        expected_values = {}
        if board_name is not None:
            expected_values['BoardName'] = board_name
        if max_num is not None:
            expected_values['MaxNum'] = max_num
        if total_num is not None:
            expected_values['TotalNum'] = total_num
        if working_num is not None:
            expected_values['WorkingNum'] = working_num
        if standby_num is not None:
            expected_values['StandbyNum'] = standby_num
        if capability is not None:
            expected_values['Capability'] = capability
        
        results = self._verifier.verify_all_fields(expected_values, int(record_index))
        
        all_pass = all(results.values())
        for field, passed in results.items():
            if passed:
                logger.info(f"{field} 验证通过")
            else:
                actual = self._verifier.get_field_value(field, int(record_index))
                logger.warn(f"{field} 验证失败: 期望={expected_values[field]}, 实际={actual}")
        
        return all_pass
    
    @keyword("获取解析记录数量")
    def get_parsed_record_count(self) -> int:
        """
        获取解析到的记录数量
        
        Returns:
            记录数量
            
        Example:
            | ${count}= | 获取解析记录数量 |
        """
        return len(self._verifier.parsed_data)
