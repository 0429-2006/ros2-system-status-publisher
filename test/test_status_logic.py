# SPDX-FileCopyrightText: 2026 Haruki Kato
# SPDX-License-Identifier: MIT
import unittest

from system_status_publisher.status_logic import (
    format_status,
    memory_used_percent,
    parse_loadavg,
    parse_meminfo,
)


class TestStatusLogic(unittest.TestCase):

    def test_parse_loadavg(self):
        self.assertEqual(
            parse_loadavg('0.42 0.30 0.20 1/234 5678\n'),
            (0.42, 0.30, 0.20),
        )

    def test_parse_loadavg_rejects_invalid_text(self):
        with self.assertRaises(ValueError):
            parse_loadavg('not-a-number 0.30 0.20\n')

    def test_memory_used_percent(self):
        meminfo = parse_meminfo(
            'MemTotal:       1000 kB\n'
            'MemFree:         100 kB\n'
            'MemAvailable:    250 kB\n'
        )
        self.assertEqual(memory_used_percent(meminfo), 75.0)

    def test_memory_used_percent_requires_available(self):
        with self.assertRaises(ValueError):
            memory_used_percent({'MemTotal': 1000})

    def test_format_status_ok(self):
        self.assertEqual(
            format_status(0.42, 37.5, 85.0),
            'OK load1=0.42 memory_used=37.5%',
        )

    def test_format_status_warn_at_threshold(self):
        self.assertEqual(
            format_status(1.25, 85.0, 85.0),
            'WARN load1=1.25 memory_used=85.0%',
        )


if __name__ == '__main__':
    unittest.main()
