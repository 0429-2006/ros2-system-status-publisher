# ROS 2 System Status Publisher

<!-- SPDX-FileCopyrightText: 2026 Haruki Kato -->
<!-- SPDX-License-Identifier: MIT -->

ロボットや開発用PCの負荷状態をROS 2トピックとして配信する、小さなPythonパッケージです。
Linuxの `/proc/loadavg` と `/proc/meminfo` を読み取り、ロードアベレージとメモリ使用率を定期的にパブリッシュします。
メモリ使用率がしきい値を超えると、状態トピックに `WARN` と表示されるため、ログ収集や監視用ノードと組み合わせて使えます。

## ノード

### `system_status_node`

PCの負荷状態を読み取り、以下のトピックへパブリッシュするノードです。

| トピック | 型 | 内容 |
| --- | --- | --- |
| `/system/load_average_1min` | `std_msgs/msg/Float64` | 過去1分間のロードアベレージ |
| `/system/memory_used_percent` | `std_msgs/msg/Float64` | メモリ使用率（0〜100%） |
| `/system/status` | `std_msgs/msg/String` | 人が読みやすい状態文字列。例: `OK load1=0.42 memory_used=37.5%` |

メモリ使用率が `memory_warn_percent` 以上になると、`/system/status` の先頭が `WARN` になります。

## パラメータ

| 名前 | 型 | 初期値 | 内容 |
| --- | --- | --- | --- |
| `publish_period_sec` | double | `1.0` | パブリッシュ間隔（秒） |
| `memory_warn_percent` | double | `85.0` | `WARN` と判定するメモリ使用率（%） |

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3.12
- ROS 2以外に追加で必要なPythonライブラリはありません

`/proc` を読むため、Linux環境で実行してください。

## 実行方法

ROS 2ワークスペースの `src` 以下にこのリポジトリを配置し、ビルドしてください。

```console
$ cd ~/ros2_ws/src
$ git clone https://github.com/0429-2006/ros2-system-status-publisher.git
$ cd ~/ros2_ws
$ colcon build --packages-select system_status_publisher
$ source install/setup.bash
$ ros2 run system_status_publisher system_status_node
```

別のターミナルでトピックを確認できます。

```console
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /system/status
```

パラメータを変更する場合は、次のように実行します。

```console
$ ros2 run system_status_publisher system_status_node --ros-args -p publish_period_sec:=0.5 -p memory_warn_percent:=70.0
```

launchファイルからも起動できます。

```console
$ ros2 launch system_status_publisher system_status.launch.py
```

## テスト

ROS 2に依存しない計算ロジックは、標準ライブラリの `unittest` でテストできます。

```console
$ python3 -m unittest discover -s test -v
```

GitHub Actionsでは、`main` ブランチへのプッシュ時と、`main` ブランチを対象とするプルリクエスト時に、Ubuntu 24.04とPython 3.12でこのテストを実行します。

## ライセンス

Copyright (c) 2026 Haruki Kato

このソフトウェアはMIT Licenseで公開しています。詳細は `LICENSE` を参照してください。
