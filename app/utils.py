import re
import time
from datetime import datetime

def pascal_to_snake(name: str) -> str:
    """
    将大驼峰命名转换为下划线命名。
    规则：
    - 普通单词边界：UserProfile -> user_profile
    - 连续大写字母（缩写）：HTTPServer -> http_server
    - 混合缩写与普通单词：XMLHTTPRequest -> xml_http_request
    """
    # 在小写/数字后遇到大写字母时插入下划线
    s1 = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', name)
    # 在大写字母后遇到“大写+小写”时插入下划线（处理连续大写的结尾）
    s2 = re.sub(r'(?<=[A-Z])(?=[A-Z][a-z])', '_', s1)
    return s2.lower()

def get_timestamp(unit: str = 'ms') -> int:
    """
    获取当前时间戳（整数），支持秒、毫秒、纳秒精度。
    
    Args:
        unit (str): 时间单位，可选值：
            - 's' 或 'seconds'   : 秒
            - 'ms' 或 'milliseconds': 毫秒
            - 'ns' 或 'nanoseconds': 纳秒
            默认值为 's'。
    
    Returns:
        int: 对应精度的整数时间戳。
    
    Raises:
        ValueError: 当 unit 参数不在允许范围内时抛出。
    
    Examples:
        >>> get_timestamp('s')
        1712345678
        >>> get_timestamp('ms')
        1712345678123
        >>> get_timestamp('ns')
        1712345678123456789
    """
    # 获取纳秒级时间戳（最精确的基准）
    ns = time.time_ns()
    
    # 根据单位进行换算
    if unit in ('s', 'seconds'):
        return ns // 1_000_000_000
    elif unit in ('ms', 'milliseconds'):
        return ns // 1_000_000
    elif unit in ('ns', 'nanoseconds'):
        return ns
    else:
        raise ValueError(f"不支持的单位 '{unit}'，允许的值: 's', 'ms', 'ns' 或全称")

def get_datetime_from_timestamp(timestamp: int, unit: str = 'ms') -> datetime:
    """
    将时间戳转换为datetime对象，支持秒、毫秒精度。
    
    Args:
        timestamp (int): 时间戳
        unit (str): 时间单位，可选值：
            - 's' 或 'seconds'   : 秒
            - 'ms' 或 'milliseconds': 毫秒
            默认值为 's'。
    Returns:
        datetime: 转换后的datetime对象。
    Raises:
        ValueError: 当 unit 参数不在允许范围内时抛出。
    Examples:
        >>> get_datetime_from_timestamp(1712345678)
        datetime.datetime(2026, 4, 3, 10, 14, 38)
        >>> get_datetime_from_timestamp(1712345678123, 'ms')
        datetime.datetime(2026, 4, 3, 10, 14, 38, 123000)
    """
    if unit in ('s', 'seconds'):
        timestamp_len = 10
    elif unit in ('ms', 'milliseconds'):
        timestamp_len = 13
    else:
        raise ValueError(f"不支持的单位 '{unit}'，允许的值: 's','seconds', 'ms', 'milliseconds'")        
    #精度差
    precision_diff = len(str(timestamp)) - timestamp_len
    if precision_diff < 0:
        raise ValueError(f"时间戳精度不够，无法生成对应精度要求的datetime对象，unit: {unit},需要时间戳精度为{timestamp_len}位，实际时间戳精度为{len(str(timestamp))}位")
    # timestamp的实际精度与秒级精度相差的位数
    trans_diff =len(str(timestamp)) - 10
    #生成对应精度的timestamp float
    precision_timestamp = timestamp / 10**trans_diff
    print(f"precision_timestamp: {precision_timestamp},timestamp: {timestamp},precision_diff: {precision_diff},trans_diff: {trans_diff}")
    return datetime.fromtimestamp(precision_timestamp)
    