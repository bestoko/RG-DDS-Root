# RG DDS 首次 OTA · V1.5.25 → V1.6.27

[下载 GitHub 备份](https://github.com/bestoko/RG-DDS-Root/releases/download/ota-v1.5.25-to-v1.6.27/RG-DDS_OTA_V1.5.25_to_V1.6.27_incremental.zip) · [官方原始链接](http://iotdown.mayitek.com/delta/1785998051/42771984/fJDcB1WW.zip) · [SHA-256 校验文件](SHA256SUMS)

2026-12-18 在运行 V1.5.25 的 RG DDS 上，通过 ADB logcat 读取系统更新应用 FotaApp 2.1.45 的检查更新响应，从 `data.version.deltaUrl` 下载原始 ZIP。GitHub 备份仅修改文件名，文件内容的 SHA-256 与服务器返回值一致。

这是 **A/B 增量 OTA**，依赖旧版分区内容，无法作为全量固件恢复设备。若已修补 `init_boot` 等分区，更新时可能无法通过校验。

| 项目 | 记录 |
| --- | --- |
| 官方发布日期 | 2026-12-17 |
| 来源版本 | V1.5.25 · `BQ2A.260427.001-BP2A.250705.008_20261201-2044` |
| 目标版本 | V1.6.27 · `BQ2A.260427.001-BP2A.250705.008_20261216-1428` |
| 官方文件名 | `fJDcB1WW.zip` |
| Delta ID | `42771984` |
| 文件大小 | 628,181,196 字节 |
| SHA-256 | `90c476f2c7faa54c1b0e2a2f41012589917432e65f6dab4a11ef875a17be17d2` |

将 ZIP 和本目录的 `SHA256SUMS` 放在同一目录，运行 `sha256sum -c SHA256SUMS` 即可核对。
