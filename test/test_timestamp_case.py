from app.utils import get_timestamp, get_datetime_from_timestamp
from datetime import datetime


def test_get_timestamp_seconds():
    timestamp = get_timestamp('s')
    assert len(str(timestamp)) == 10

def test_get_timestamp_milliseconds():
    timestamp = get_timestamp('ms')
    assert len(str(timestamp)) == 13
def test_get_timestamp_nanoseconds():
    timestamp = get_timestamp('ns')
    assert len(str(timestamp)) == 19

def test_get_datetime_from_timestamp_ns_to_s():
    timestamp = get_timestamp('ns')
    datetime = get_datetime_from_timestamp(timestamp, 's')
    compare_datetime = datetime.fromtimestamp(timestamp / 1_000_000_000)
    assert datetime == compare_datetime
def test_get_datetime_from_timestamp_ns_to_ms():
    timestamp = get_timestamp('ns')
    datetime = get_datetime_from_timestamp(timestamp, 'ms')
    compare_datetime = datetime.fromtimestamp(timestamp / 1_000_000_000)
    assert datetime == compare_datetime
def test_get_datetime_from_timestamp_ns_to_ns():
    timestamp = get_timestamp('ns')
    try:
        get_datetime_from_timestamp(timestamp, 'ns')
        assert False
    except ValueError as e:
        assert str(e) == "不支持的单位 'ns'，允许的值: 's','seconds', 'ms', 'milliseconds'"

def test_get_datetime_from_timestamp_ms_to_s():
    timestamp = get_timestamp('ms')
    datetime = get_datetime_from_timestamp(timestamp, 's')
    compare_datetime = datetime.fromtimestamp(timestamp / 1_000)
    assert datetime == compare_datetime
def test_get_datetime_from_timestamp_ms_to_ms():
    timestamp = get_timestamp('ms')
    datetime = get_datetime_from_timestamp(timestamp, 'ms')
    compare_datetime = datetime.fromtimestamp(timestamp / 1_000)
    assert datetime == compare_datetime
def test_get_datetime_from_timestamp_ms_to_ns():
    timestamp = get_timestamp('ms')
    try:
        get_datetime_from_timestamp(timestamp, 'ns')
        assert False
    except ValueError as e:
        assert str(e) == "不支持的单位 'ns'，允许的值: 's','seconds', 'ms', 'milliseconds'"
def test_get_datetime_from_timestamp_s_to_s():
    timestamp = get_timestamp('s')
    datetime = get_datetime_from_timestamp(timestamp, 's')
    compare_datetime = datetime.fromtimestamp(timestamp)
    assert datetime == compare_datetime
def test_get_datetime_from_timestamp_s_to_ms():
    timestamp = get_timestamp('s')
    try:
        get_datetime_from_timestamp(timestamp, 'ms')
        assert False
    except ValueError as e:
        assert str(e) == "时间戳精度不够，无法生成对应精度要求的datetime对象，unit: ms,需要时间戳精度为13位，实际时间戳精度为10位"

def test_get_datetime_from_timestamp_s_to_ns():
    timestamp = get_timestamp('s')
    try:
        get_datetime_from_timestamp(timestamp, 'ns')
        assert False
    except ValueError as e:
        assert str(e) == "不支持的单位 'ns'，允许的值: 's','seconds', 'ms', 'milliseconds'"

if __name__ == "__main__":
    test_get_timestamp_seconds()
    test_get_timestamp_milliseconds()
    test_get_timestamp_nanoseconds()
    test_get_datetime_from_timestamp_ns_to_s()
    test_get_datetime_from_timestamp_ns_to_ms()
    test_get_datetime_from_timestamp_ns_to_ns()
    test_get_datetime_from_timestamp_ms_to_s()
    test_get_datetime_from_timestamp_ms_to_ms()
    test_get_datetime_from_timestamp_ms_to_ns()
    test_get_datetime_from_timestamp_s_to_s()
    test_get_datetime_from_timestamp_s_to_ms()
    test_get_datetime_from_timestamp_s_to_ns()