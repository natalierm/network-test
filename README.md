# Network Connectivity Tester

A command-line application that checks network connectivity using ICMP (ping) and outputs results in CSV format.

## Features

- Checks network connectivity using ICMP ping
- Outputs results in CSV format
- Supports both IP addresses and DNS names
- Outputs in UTC timezone
- Records response time and bytes transmitted

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for package management.

```bash
# Create a virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies using uv
uv pip install -r requirements.txt

# Install in development mode
uv pip install -e .
```

## Usage

You can run the script using either the installed command or `uvx`:

```bash
# Using the installed command (requires install with pip -e):
network-test example.com
network-test 8.8.8.8

# Using uvx (recommended, no install required):
# uvx automatically installs dependencies from pyproject.toml
uvx run network_test.main example.com
uvx run network_test.main 8.8.8.8

# Run with specific Python version and system packages:
uvx --python 3.11 --system-packages run network_test.main example.com

# View current dependencies in the uvx environment:
uvx pip freeze

# Install additional dependencies temporarily:
uvx pip install requests  # Just for this run
```

The output will be in CSV format with the following columns:
- timestamp (UTC)
- target (IP/DNS)
- protocol
- status (success/failure)
- response_time (ms)
- bytes_transmitted

## Cron Setup

To run the check every 5 minutes and log to a file, you can use either system-wide or user-level crontab:

### System-wide setup (requires root)

```bash
# Add to /etc/cron.d/network-test
*/5 * * * * root /path/to/venv/bin/network-test example.com >> /var/log/network-test/connectivity.csv 2>&1
```

### User-level setup (recommended)

```bash
# Create log directory
mkdir -p ~/logs/network-test

# Add to your crontab (crontab -e):
*/5 * * * * cd ~/src/network-test && uvx dist/network_test-0.1.0.tar.gz 8.8.8.8 >> ~/logs/network-test/connectivity.csv 2>&1
```

## Log Rotation

### System-wide setup (requires root)

Create `/etc/logrotate.d/network-test`:

```
/var/log/network-test/connectivity.csv {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    create 0640 root root
}
```

### User-level setup (recommended)

Create `~/.config/logrotate/network-test.conf`:

```
~/logs/network-test/connectivity.csv {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    create 0640
}
```

Add to your crontab to run logrotate daily:
```bash
# Add to your crontab (crontab -e):
0 0 * * * /usr/sbin/logrotate ~/.config/logrotate/network-test.conf
```

## Development

### Running Tests

```bash
pytest
```

### Project Structure

```
network-test/
├── src/
│   └── network_test/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

## License

MIT License