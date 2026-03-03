*** Settings ***
Documentation     BFD Location Board 回显检查关键字资源文件
...               提供检查 show bfd location-board 命令回显的关键字
Library           Collections
Library           String
Library           ../lib/ztesw/function/utils/bfd_location_board_verify_new.py

*** Keywords ***
检查BFD Location Board回显
    [Documentation]    解析并检查BFD Location Board回显
    ...    Arguments:
    ...        output: 命令输出文本
    ...    Returns:
    ...        解析后的数据列表
    [Arguments]    ${output}
    ${result}=    解析BFD Location Board回显    ${output}
    RETURN    ${result}

检查BoardName值
    [Documentation]    验证BoardName字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的BoardName值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证BoardName    ${expected}    ${record_index}
    Should Be True    ${result}    BoardName验证失败

检查MaxNum值
    [Documentation]    验证MaxNum字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的MaxNum值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证MaxNum    ${expected}    ${record_index}
    Should Be True    ${result}    MaxNum验证失败

检查TotalNum值
    [Documentation]    验证TotalNum字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的TotalNum值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证TotalNum    ${expected}    ${record_index}
    Should Be True    ${result}    TotalNum验证失败

检查WorkingNum值
    [Documentation]    验证WorkingNum字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的WorkingNum值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证WorkingNum    ${expected}    ${record_index}
    Should Be True    ${result}    WorkingNum验证失败

检查StandbyNum值
    [Documentation]    验证StandbyNum字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的StandbyNum值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证StandbyNum    ${expected}    ${record_index}
    Should Be True    ${result}    StandbyNum验证失败

检查Capability值
    [Documentation]    验证Capability字段值是否符合预期
    ...    Arguments:
    ...        expected: 期望的Capability值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${expected}    ${record_index}=0
    ${result}=    验证Capability    ${expected}    ${record_index}
    Should Be True    ${result}    Capability验证失败

检查BFD Location Board所有字段值
    [Documentation]    验证BFD Location Board的所有字段值
    ...    Arguments:
    ...        board_name: 期望的BoardName值
    ...        max_num: 期望的MaxNum值
    ...        total_num: 期望的TotalNum值
    ...        working_num: 期望的WorkingNum值
    ...        standby_num: 期望的StandbyNum值
    ...        capability: 期望的Capability值
    ...        record_index: 记录索引，默认为0
    [Arguments]    ${board_name}=${None}    ${max_num}=${None}    ${total_num}=${None}
    ...            ${working_num}=${None}    ${standby_num}=${None}    ${capability}=${None}
    ...            ${record_index}=0
    ${result}=    验证BFD Location Board所有字段    board_name=${board_name}
    ...           max_num=${max_num}    total_num=${total_num}    working_num=${working_num}
    ...           standby_num=${standby_num}    capability=${capability}    record_index=${record_index}
    Should Be True    ${result}    BFD Location Board字段验证失败

获取BoardName字段值
    [Documentation]    获取BoardName字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        BoardName字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取BoardName    ${record_index}
    RETURN    ${value}

获取MaxNum字段值
    [Documentation]    获取MaxNum字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        MaxNum字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取MaxNum    ${record_index}
    RETURN    ${value}

获取TotalNum字段值
    [Documentation]    获取TotalNum字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        TotalNum字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取TotalNum    ${record_index}
    RETURN    ${value}

获取WorkingNum字段值
    [Documentation]    获取WorkingNum字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        WorkingNum字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取WorkingNum    ${record_index}
    RETURN    ${value}

获取StandbyNum字段值
    [Documentation]    获取StandbyNum字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        StandbyNum字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取StandbyNum    ${record_index}
    RETURN    ${value}

获取Capability字段值
    [Documentation]    获取Capability字段的值
    ...    Arguments:
    ...        record_index: 记录索引，默认为0
    ...    Returns:
    ...        Capability字段值
    [Arguments]    ${record_index}=0
    ${value}=    获取Capability    ${record_index}
    RETURN    ${value}

获取记录总数
    [Documentation]    获取解析到的记录数量
    ...    Returns:
    ...        记录数量
    ${count}=    获取解析记录数量
    RETURN    ${count}
