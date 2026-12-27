# SPDX-FileCopyrightText: 2026 Haruki Kato
# SPDX-License-Identifier: MIT
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='system_status_publisher',
            executable='system_status_node',
            name='system_status_node',
            output='screen',
        ),
    ])
