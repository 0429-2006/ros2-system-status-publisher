# SPDX-FileCopyrightText: 2026 Haruki Kato
# SPDX-License-Identifier: MIT
from setuptools import find_packages, setup

package_name = 'system_status_publisher'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch',
         ['launch/system_status.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Haruki Kato',
    maintainer_email='0429-2006@users.noreply.github.com',
    description='Publishes Linux load average and memory usage as ROS 2 topics.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'system_status_node = '
            'system_status_publisher.system_status_node:main',
        ],
    },
)
