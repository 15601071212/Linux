*** Settings ***
Documentation     BFD Location Board 回显验证测试用例
...               测试 show bfd location-board 命令回显解析和验证功能
Resource          检查BFD_Location_board关键字_new.robot
Library           Collections

*** Variables ***
${BFD_OUTPUT_LINE1}    98.2(config)#show bfd location-board
${BFD_OUTPUT_LINE2}    Name        MaxNum     TotalNum   WorkingNum StandbyNum Capability
${BFD_OUTPUT_LINE3}    PFU-0/6     4000       0          0          0          MASTER_SLAVE
${BFD_OUTPUT_LINE4}    PFU-0/7     2000       10         5          5          SLAVE

*** Keywords ***
获取单条记录测试数据
    [Documentation]    获取单条BFD Location Board记录的测试数据
    ${output}=    Catenate    SEPARATOR=\n    ${BFD_OUTPUT_LINE1}    ${BFD_OUTPUT_LINE2}    ${BFD_OUTPUT_LINE3}
    RETURN    ${output}

获取多条记录测试数据
    [Documentation]    获取多条BFD Location Board记录的测试数据
    ${output}=    Catenate    SEPARATOR=\n    ${BFD_OUTPUT_LINE1}    ${BFD_OUTPUT_LINE2}    ${BFD_OUTPUT_LINE3}    ${BFD_OUTPUT_LINE4}
    RETURN    ${output}

*** Test Cases ***
测试解析BFD Location Board单条记录
    [Documentation]    验证解析单条BFD Location Board记录
    [Tags]    BFD    解析    单条记录
    ${output}=    获取单条记录测试数据
    ${result}=    检查BFD Location Board回显    ${output}
    ${count}=    获取记录总数
    Should Be Equal As Integers    ${count}    1    应解析出1条记录

测试验证BoardName字段
    [Documentation]    验证BoardName字段值
    [Tags]    BFD    验证    BoardName
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查BoardName值    PFU-0/6

测试验证MaxNum字段
    [Documentation]    验证MaxNum字段值
    [Tags]    BFD    验证    MaxNum
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查MaxNum值    4000

测试验证TotalNum字段
    [Documentation]    验证TotalNum字段值
    [Tags]    BFD    验证    TotalNum
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查TotalNum值    0

测试验证WorkingNum字段
    [Documentation]    验证WorkingNum字段值
    [Tags]    BFD    验证    WorkingNum
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查WorkingNum值    0

测试验证StandbyNum字段
    [Documentation]    验证StandbyNum字段值
    [Tags]    BFD    验证    StandbyNum
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查StandbyNum值    0

测试验证Capability字段
    [Documentation]    验证Capability字段值
    [Tags]    BFD    验证    Capability
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查Capability值    MASTER_SLAVE

测试验证所有字段
    [Documentation]    验证所有字段值
    [Tags]    BFD    验证    所有字段
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    检查BFD Location Board所有字段值
    ...    board_name=PFU-0/6
    ...    max_num=4000
    ...    total_num=0
    ...    working_num=0
    ...    standby_num=0
    ...    capability=MASTER_SLAVE

测试获取字段值
    [Documentation]    测试获取各字段值的功能
    [Tags]    BFD    获取    字段值
    ${output}=    获取单条记录测试数据
    检查BFD Location Board回显    ${output}
    ${board_name}=    获取BoardName字段值
    ${max_num}=    获取MaxNum字段值
    ${total_num}=    获取TotalNum字段值
    ${working_num}=    获取WorkingNum字段值
    ${standby_num}=    获取StandbyNum字段值
    ${capability}=    获取Capability字段值
    Should Be Equal    ${board_name}    PFU-0/6
    Should Be Equal    ${max_num}    4000
    Should Be Equal    ${total_num}    0
    Should Be Equal    ${working_num}    0
    Should Be Equal    ${standby_num}    0
    Should Be Equal    ${capability}    MASTER_SLAVE

测试解析多条BFD Location Board记录
    [Documentation]    验证解析多条BFD Location Board记录
    [Tags]    BFD    解析    多条记录
    ${output}=    获取多条记录测试数据
    ${result}=    检查BFD Location Board回显    ${output}
    ${count}=    获取记录总数
    Should Be Equal As Integers    ${count}    2    应解析出2条记录

测试验证多条记录的字段值
    [Documentation]    验证多条记录中不同索引的字段值
    [Tags]    BFD    验证    多条记录
    ${output}=    获取多条记录测试数据
    检查BFD Location Board回显    ${output}
    # 验证第一条记录
    检查BoardName值    PFU-0/6    0
    检查MaxNum值    4000    0
    检查Capability值    MASTER_SLAVE    0
    # 验证第二条记录
    检查BoardName值    PFU-0/7    1
    检查MaxNum值    2000    1
    检查TotalNum值    10    1
    检查WorkingNum值    5    1
    检查StandbyNum值    5    1
    检查Capability值    SLAVE    1

测试完整验证流程
    [Documentation]    完整测试解析和验证流程
    [Tags]    BFD    完整流程
    ${output}=    获取单条记录测试数据
    # 解析回显
    ${result}=    检查BFD Location Board回显    ${output}
    # 验证记录数量
    ${count}=    获取记录总数
    Should Be Equal As Integers    ${count}    1
    # 验证各字段
    检查BoardName值    PFU-0/6
    检查MaxNum值    4000
    检查TotalNum值    0
    检查WorkingNum值    0
    检查StandbyNum值    0
    检查Capability值    MASTER_SLAVE
    # 获取并验证字段值
    ${board_name}=    获取BoardName字段值
    Should Be Equal    ${board_name}    PFU-0/6
    Log    BFD Location Board 验证完成: ${board_name}
