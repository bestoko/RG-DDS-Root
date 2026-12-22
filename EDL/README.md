# RG DDS · Qualcomm 9008 使用说明

[English](README.en.md) · [下载页](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27) · [分区索引](INDEX.md) · [返回首页](../README.md)

适用设备为 ANBERNIC RG DDS，实测系统 V1.6.27、Android 16、UFS。9008（EDL）可在 Android 或 Recovery 无法启动时连接设备。**如果只是安装 KernelSU Next，优先使用[首页的 fastbootd 流程](../README.md)，无需进入 9008。**

## 先选对文件

| 目的 | 文件 |
| --- | --- |
| 连接本机验证过的 Firehose | [xbl_s_devprg_ns.melf](tools/xbl_s_devprg_ns.melf) |
| 识别串口、备份启动分区、解包镜像 | [工具目录](tools/) 或 Release 中的 RG-DDS-9008-tools.zip |
| 恢复 V1.6.27 原厂启动镜像或自行修补 | [原厂 init_boot](../backup/V1.6.27/init_boot_a.img) |
| 使用 KernelSU Next v3.4.2 内置 LKM | [修补版 init_boot](../patched/V1.6.27/kernelsu_next_patched_20261218_122521.img) |

> [!WARNING]
> 本次采集时 A 槽运行 V1.6.27，**读出的 init_boot_a 已修补**。Release 的 stock 文件来自 OTA 后、修补前的单独备份，SHA-256 与 OTA 目标一致。请按系统版本和当前槽选择。B 槽保留旧版启动组件，实测切到 B 后出现红色启动警告，无法正常进系统。不要靠切槽试错。

## 1. 关机进入 9008

1. 提前充电，准备稳定的数据线。Windows 安装可信来源的 Qualcomm HS-USB QDLoader 9008 串口驱动，断开其他高通设备。关闭可能占用串口的刷机工具。
2. 拔线并完全关机。**同时按住音量＋和音量－，保持按住并将 USB 数据线接入电脑**。检测到端口后松手。此步骤已在 RG DDS 实机验证。
3. 打开设备管理器的“端口 (COM 和 LPT)”，确认出现 Qualcomm HS-USB QDLoader 9008。COM 编号由电脑分配。设备可能全程黑屏。也可以在下面的 Python 环境中运行 `python tools/watch-9008.py 180`，在插线前开始监听。
4. 已经连好时可运行 `python -m serial.tools.list_ports -v`，确认硬件 ID 为 `05C6:9008`。如果显示 Recovery、Fastboot、900E 或未知设备，先排查模式、驱动和线缆。不要继续发送命令。

## 2. 建立只读备份

以下示例在 Windows PowerShell 下运行。使用 Python 3.11、Git，打开仓库的 EDL 目录，或先解压工具 ZIP 并进入包含 tools 的目录。把第三方依赖和本机备份放在仓库之外。

```powershell
python -m pip install pyserial colorama zstandard
git clone https://github.com/bkerler/edl.git "$HOME/rgdds-edl"
git -C "$HOME/rgdds-edl" checkout 2ce7cf2d8e7767e0d7f1bba9b25905a5095f85c4
Get-FileHash tools/xbl_s_devprg_ns.melf -Algorithm SHA256
```

核对编程器 SHA-256 为 `6965176655fa2f7b767b6a3a4ea1aea2a70e621ec4ac8bfc4b82ee47fccbe27b`。编程器会在设备上运行，仅使用可信文件。

```powershell
python tools/backup.py --edl "$HOME/rgdds-edl" --out "$HOME/RG-DDS-backup-01" --reset boot_a init_boot_a vendor_boot_a vbmeta_a boot_b init_boot_b vendor_boot_b vbmeta_b
```

- 输出目录必须是新目录。脚本通过 Sahara v3 加载编程器，检查 UFS 与 GPT 校验值，再按本机分区名读取。支持的名称见 `python tools/backup.py -h`。本例只备份所列八项。
- 仅在全部读取成功后，`--reset` 才会请求重启。未完成的文件以 .part 结尾，不能用作恢复镜像。检查输出目录中的 SHA256SUMS 并另外保留一份副本。
- 传输错误时先停止，等串口释放，重新进入 9008 后换新目录再试。不要同时运行多个客户端。若设备进入关机充电界面，拔线后单独长按电源键启动。
- 实机验证过上述连接与回读流程，整理后的脚本另做离线验证。工具仅提供读取和可选重启，没有刷写、擦除、改槽或修复 GPT 功能。

## 3. 取用分区归档

先查 [INDEX.md](INDEX.md)。仓库中的 .img 为原始镜像，.zst 需解压。分卷必须下载同一文件的全部连续编号；单个分卷不能刷入。将所需附件和 partitions.json 放在同一下载目录，再用下例解包。脚本只在本地生成文件，校验原始大小和 SHA-256 后才改名。

```powershell
python tools/unpack.py system_a "$HOME/Downloads" "$HOME/system_a.img"
```

下载文件可用 `Get-FileHash` 对照 [Release 校验表](RELEASE-SHA256SUMS)。解包结果对照 [分区清单](partitions.json)。仓库内的镜像可在完整克隆中直接解包。

## 4. 恢复边界

- 本机使用[虚拟 A/B](https://source.android.com/docs/core/ota/virtual_ab)，旧槽未必保有能独立启动的系统。先记录运行版本与槽位，再备份。原厂与修补版 init_boot 是二选一的镜像，不要把它们分别写入两个槽。
- 优先用本机、同版本、同槽的已验证备份。禁止照搬其他机器的 GPT、NV、校准或启动状态。不要执行整盘擦除、格式化或盲目写入整套分区。这里没有全量救砖包或通用 rawprogram.xml。
- 已验证硬件进入 9008、读取分区、原厂 UEFI B 同内容写回，以及用本机切槽前的备份恢复启动状态。不保证损坏程度不同的设备都可恢复。UEFI 包含签名，改 Logo 后刷回可能无法启动。
- Firehose 取自 [DenrianWeiss/dds-linux](https://github.com/DenrianWeiss/dds-linux/tree/6a27a888b9e25040fc0470a70130cadaaee5e343/blob)，Sahara 接口来自 [B. Kerler 的 edl](https://github.com/bkerler/edl)。仅在本人拥有或获授权维护的设备上使用。
