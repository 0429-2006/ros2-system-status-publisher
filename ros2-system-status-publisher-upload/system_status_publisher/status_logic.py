# SPDX-FileCopyrightText: 2026 Haruki Kato
# SPDX-License-Identifier: MIT
"""ROS-independent logic for reading Linux system status."""


def parse_loadavg(text):
    """Return the 1, 5 and 15 minute load averages from /proc/loadavg."""
    fields = text.split()
    if len(fields) < 3:
        raise ValueError('loadavg must contain at least three values')
    try:
        values = tuple(float(field) for field in fields[:3])
    except ValueError as exc:
        raise ValueError('loadavg values must be numbers') from exc
    if any(value < 0 for value in values):
        raise ValueError('loadavg values must not be negative')
    return values


def parse_meminfo(text):
    """Return /proc/meminfo values as a dict of kibibytes."""
    values = {}
    for line in text.splitlines():
        if ':' not in line:
            continue
        name, rest = line.split(':', 1)
        fields = rest.split()
        if not fields:
            continue
        try:
            values[name.strip()] = int(fields[0])
        except ValueError:
            continue
    return values


def memory_used_percent(meminfo):
    """Calculate memory usage from MemTotal and MemAvailable."""
    try:
        total = meminfo['MemTotal']
        available = meminfo['MemAvailable']
    except KeyError as exc:
        raise ValueError('MemTotal and MemAvailable are required') from exc
    if total <= 0:
        raise ValueError('MemTotal must be positive')
    if available < 0 or available > total:
        raise ValueError('MemAvailable must be between 0 and MemTotal')
    return (total - available) / total * 100.0


def format_status(load_average_1min, memory_percent, warn_percent):
    """Format a human-readable status string."""
    if load_average_1min < 0:
        raise ValueError('load average must not be negative')
    if not 0.0 <= memory_percent <= 100.0:
        raise ValueError('memory percent must be between 0 and 100')
    if not 0.0 <= warn_percent <= 100.0:
        raise ValueError('warn percent must be between 0 and 100')
    level = 'WARN' if memory_percent >= warn_percent else 'OK'
    return (
        f'{level} load1={load_average_1min:.2f} '
        f'memory_used={memory_percent:.1f}%'
    )
