# SPDX-FileCopyrightText: 2026 Haruki Kato
# SPDX-License-Identifier: MIT
"""Publish Linux load average and memory usage as ROS 2 topics."""

from pathlib import Path

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64, String

from system_status_publisher.status_logic import (
    format_status,
    memory_used_percent,
    parse_loadavg,
    parse_meminfo,
)


class SystemStatusNode(Node):
    """Read /proc and publish system status periodically."""

    def __init__(self):
        super().__init__('system_status_node')
        self.declare_parameter('publish_period_sec', 1.0)
        self.declare_parameter('memory_warn_percent', 85.0)

        period = float(self.get_parameter('publish_period_sec').value)
        self._warn_percent = float(
            self.get_parameter('memory_warn_percent').value)
        if period <= 0:
            raise ValueError('publish_period_sec must be positive')
        if not 0.0 <= self._warn_percent <= 100.0:
            raise ValueError('memory_warn_percent must be between 0 and 100')

        self._load_pub = self.create_publisher(
            Float64, 'system/load_average_1min', 10)
        self._memory_pub = self.create_publisher(
            Float64, 'system/memory_used_percent', 10)
        self._status_pub = self.create_publisher(String, 'system/status', 10)
        self._timer = self.create_timer(period, self._publish_status)
        self.get_logger().info('system_status_node started')

    def _publish_status(self):
        try:
            load1 = parse_loadavg(
                Path('/proc/loadavg').read_text(encoding='utf-8'))[0]
            memory_percent = memory_used_percent(parse_meminfo(
                Path('/proc/meminfo').read_text(encoding='utf-8')))
            status = format_status(load1, memory_percent, self._warn_percent)
        except (OSError, ValueError) as exc:
            self.get_logger().error(f'failed to read system status: {exc}')
            return

        self._load_pub.publish(Float64(data=load1))
        self._memory_pub.publish(Float64(data=memory_percent))
        self._status_pub.publish(String(data=status))


def main(args=None):
    rclpy.init(args=args)
    node = SystemStatusNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
