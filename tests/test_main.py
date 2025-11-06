import pytest
from unittest.mock import patch, MagicMock
from network_test.main import check_host, write_csv_output
import datetime
import sys
import io

@pytest.fixture
def mock_ping():
    with patch('network_test.main.ping') as mock:
        yield mock

@pytest.fixture
def mock_resolve():
    with patch('network_test.main.resolve') as mock:
        yield mock

def test_check_host_success(mock_ping, mock_resolve):
    # Setup
    mock_resolve.return_value = "192.168.1.1"
    mock_result = MagicMock()
    mock_result.is_alive = True
    mock_result.avg_rtt = 20.5
    mock_result.packets_sent = 1
    mock_ping.return_value = mock_result
    
    # Execute
    result = check_host("example.com")
    
    # Assert
    assert result['target'] == "example.com"
    assert result['protocol'] == "icmp"
    assert result['status'] == "success"
    assert result['response_time'] == 20.5
    assert result['bytes_transmitted'] == 56
    assert isinstance(result['timestamp'], str)

def test_check_host_failure(mock_ping, mock_resolve):
    # Setup
    mock_resolve.side_effect = Exception("DNS resolution failed")
    
    # Execute
    result = check_host("invalid.example")
    
    # Assert
    assert result['target'] == "invalid.example"
    assert result['protocol'] == "icmp"
    assert result['status'] == "failure"
    assert result['response_time'] is None
    assert result['bytes_transmitted'] is None

def test_write_csv_output():
    # Setup
    test_data = {
        'timestamp': '2025-11-05T12:00:00',
        'target': 'example.com',
        'protocol': 'icmp',
        'status': 'success',
        'response_time': 20.5,
        'bytes_transmitted': 56
    }
    
    # Redirect stdout to capture output
    stdout = io.StringIO()
    with patch('sys.stdout', stdout):
        write_csv_output(test_data)
    
    # Get output and split into lines
    output = stdout.getvalue().strip()
    fields = output.split(',')
    
    # Assert
    assert len(fields) == 6
    assert fields[0] == '2025-11-05T12:00:00'
    assert fields[1] == 'example.com'
    assert fields[2] == 'icmp'
    assert fields[3] == 'success'
    assert float(fields[4]) == 20.5
    assert int(fields[5]) == 56