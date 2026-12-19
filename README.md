# RG DDS Root Backup

本仓库保存 ANBERNIC RG DDS 的 boot 链原厂分区备份、KernelSU Next 修补后的 `init_boot`，以及修补时使用的 KernelSU Next APK。镜像均来自本机实际分区，不是通用刷机包。

本仓库仅以 KernelSU Next 作为 root 方案示例；Magisk、APatch 等其他 root 方案可自行用对应原厂镜像修补。

## 保留 Root 升级前必读（V1.5.25 → V1.6.27）

> **安装增量 OTA 前先恢复当前槽的原厂 `init_boot`。恢复后不要重启，OTA 安装完成后也先不要重启。**
>
> 本机从 B 槽升级到 A 槽。以下流程适用于已解锁、使用 KernelSU Next LKM 的设备。先用 `adb shell getprop ro.boot.slot_suffix` 确认当前槽，后续更新不要照搬槽位字母。

1. 在当前系统仍有 Root 权限时，备份现有镜像并恢复**当前版本、当前槽位**的原厂分区。本次使用 [V1.5.25 原厂 init_boot_b](backup/V1.5.25/init_boot_b.img)。回读分区并核对 [SHA-256](SHA256SUMS)。本机使用 KSU「恢复原厂镜像」后仍有字节差异，OTA 报错 `20 / VALIDATE_SOURCE_HASH_ERROR`。写回原厂备份后校验通过。
2. 保持当前 Root 会话，安装官方 OTA。确认安装成功并提示重启后，**暂不重启**。确认 OTA 目标槽，先备份其中的新版原厂镜像。
3. 任选一种方式修补目标槽：
   - 将**新版固件**对应的修补镜像刷入非活动槽的 `init_boot`（本次为 `init_boot_a`），回读核对哈希。仅用 `adb push` 复制文件不会写入分区。
   - 在 KernelSU Next 中选择「安装到未使用的槽位（OTA 后）」，按提示完成安装。
4. 确认修补成功后再重启。检查系统版本、活动槽以及 `adb shell su -c id` 是否返回 `uid=0(root)`（需先授权 Shell）。

## 版本索引

| 固件版本 | 本机运行该版本的槽位 | 原厂镜像 | KernelSU Next 修补镜像 |
| --- | --- | --- | --- |
| V1.6.27 | A | [A 槽](backup/V1.6.27/) | [init_boot_a](patched/V1.6.27/) |
| V1.5.25 | B | [A、B 槽](backup/V1.5.25/) | [init_boot_b](patched/V1.5.25/) |

管理器按 [KernelSU Next 版本](apk/v3.4.2/) 归档，[官方增量 OTA](official-ota-archive/) 按起始版本和目标版本归档。所有命令均以仓库根目录为工作目录。

## V1.6.27 分区与修补镜像（A 槽）

2026-12-18 官方 OTA 安装完成后、首次重启前，通过 ADB 和 Root 权限从目标 A 槽读取以下三个原厂分区。固件编译标识为 `BQ2A.260427.001-BP2A.250705.008_20261216-1428`。修补镜像由机上的 KernelSU Next 使用本次备份的 `init_boot_a.img` 生成，已刷入 A 槽并通过完整回读校验。

| 文件 | 字节数 | 用途 |
| --- | ---: | --- |
| [boot_a.img](backup/V1.6.27/boot_a.img) | 100,663,296 | 原厂 boot |
| [init_boot_a.img](backup/V1.6.27/init_boot_a.img) | 8,388,608 | 原厂 init_boot |
| [vbmeta_a.img](backup/V1.6.27/vbmeta_a.img) | 65,536 | 原厂 vbmeta |
| [kernelsu_next_patched_20261218_122521.img](patched/V1.6.27/kernelsu_next_patched_20261218_122521.img) | 8,388,608 | KernelSU Next v3.4.2 修补的 init_boot（`bundled=1`） |

完整校验值见 [SHA256SUMS](SHA256SUMS)。下方旧版 Fastboot 命令仅适用于 V1.5.25 的 B 槽。

## 官方 OTA 备份

[首次 OTA · V1.5.25 → V1.6.27](official-ota-archive/V1.5.25-to-V1.6.27/)（2026-12-17 发布） · [下载 GitHub 备份](https://github.com/bestoko/RG-DDS-Root/releases/download/ota-v1.5.25-to-v1.6.27/RG-DDS_OTA_V1.5.25_to_V1.6.27_incremental.zip) · [官方原始链接](http://iotdown.mayitek.com/delta/1785998051/42771984/fJDcB1WW.zip)

下载地址来自 RG DDS 系统更新应用 FotaApp 的检查更新响应，通过 ADB logcat 提取。ZIP 已与服务器提供的 SHA-256 核对一致，保存在 GitHub Releases。此包依赖 V1.5.25 原厂分区，**不能用作全量刷机包**。

## 设备信息

- 设备：ANBERNIC RG DDS（产品/board：`pineapple`，SoC：`SG6275P`）
- Android：16
- 系统 Build 指纹：`qti/pineapple/pineapple:16/BQ2A.260427.001-BP2A.250705.008/eng.builde:user/test-keys`
- 内核：`6.1.162-android14-11-maybe-dirty`（KMI `android14-11`）
- 安全补丁：`2026-04-05`
- 本机活动槽：V1.5.25 为 `_b`，V1.6.27 为 `_a`
- Bootloader：已解锁（`ro.boot.flash.locked=0`）
- Root 方案：KernelSU Next manager `v3.4.2`（package `com.rifsxd.ksunext`，versionCode `33355`），通过修补对应槽位的 `init_boot` 刷入

### V1.5.25 升级前原厂备份（A、B 槽）

版本按备份时运行的系统归档。当时活动槽为 B，A 槽的固件版本和启动状态未单独验证。

| 文件 | 字节数 | 说明 |
|---|---:|---|
| [boot_a.img](backup/V1.5.25/boot_a.img) | 100,663,296 | 槽 a 的 boot 备份，未做启动测试 |
| [boot_b.img](backup/V1.5.25/boot_b.img) | 100,663,296 | 槽 b（升级前活动槽）的 boot 备份 |
| [init_boot_a.img](backup/V1.5.25/init_boot_a.img) | 8,388,608 | 槽 a 的 init_boot 备份，未做启动测试 |
| [init_boot_b.img](backup/V1.5.25/init_boot_b.img) | 8,388,608 | 槽 b 的原厂 init_boot（未打补丁） |
| [vbmeta_a.img](backup/V1.5.25/vbmeta_a.img) | 65,536 | 槽 a 的 vbmeta 备份 |
| [vbmeta_b.img](backup/V1.5.25/vbmeta_b.img) | 65,536 | 槽 b 的 vbmeta 备份 |

### V1.5.25 修补镜像（B 槽）

| 文件 | 字节数 | 说明 |
|---|---:|---|
| [kernelsu_next_patched_20261215_140311.img](patched/V1.5.25/kernelsu_next_patched_20261215_140311.img) | 8,388,608 | 由 `backup/V1.5.25/init_boot_b.img` 经 KernelSU Next v3.4.2 修补得到 |

### KernelSU Next 管理器（两版固件共用）

| 文件 | 字节数 | 说明 |
|---|---:|---|
| [KernelSU_Next_v3.4.2_33355-release.apk](apk/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk) | 16,682,167 | 修补时使用的 KernelSU Next APK（v3.4.2，versionCode 33355） |

完整校验值见 [SHA256SUMS](SHA256SUMS)。例如在 Linux / Git Bash 中：

```bash
sha256sum -c SHA256SUMS
```

## 镜像来源（V1.5.25，B 槽）

旧版备份是在 2026-12-15 通过 DSU 启动临时 userdebug GSI（LineageOS 24.0 pure userdebug，Android 17，安全补丁 2026-11-01），并在 guest 中取得 `adb root` 后，从主系统的 `/dev/block/by-name/` 只读提取的。提取时没有写入主系统分区；之后才刷入 KernelSU Next 修补镜像。

- 升级前活动槽为 `_b`，因此 **KernelSU 修补和刷写都针对 `init_boot_b`**。
- 槽 a 的 `boot_a` / `init_boot_a` 也一并提取，仅作备份；未验证槽 a 是否能启动。
- 本机没有已知可用的 EDL/Firehose loader；请保留原厂备份，不要在没有恢复手段的情况下刷写。

## 刷入 KernelSU Next（V1.5.25，B 槽）

要求：bootloader 已解锁，且设备必须是同型号、同固件和同槽位。

1. 将 `apk/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk` 安装到设备，或确认已安装同版本 manager。
2. 进入 fastbootd（**不要直接在 bootloader 的 fastboot 中写 init_boot**；本机在该模式下会报 `unknown command`）：

```bash
adb reboot bootloader
fastboot reboot fastboot
# 等待设备重新出现，并确认：
fastboot getvar is-userspace   # 应为 yes
fastboot getvar current-slot   # 应为 b
```

3. 刷入修补后的镜像：

```bash
fastboot flash init_boot_b patched/V1.5.25/kernelsu_next_patched_20261215_140311.img
fastboot reboot
```

4. 首次启动完成后，打开 KernelSU Next，进入 **Superuser**，如需要可在右上角打开 **Show system apps**，将 **Shell (`com.android.shell`)** 设为 **Grant**，这样 `adb shell su` 才能取得 root。
5. 验证：

```bash
adb shell su -c id
# uid=0(root) gid=0(root) groups=0(root) context=u:r:ksu:s0

adb shell su -c getenforce
# Enforcing

adb shell su -c 'grep -i kernelsu /proc/modules'
# kernelsu 499712 1 - Live 0x0000000000000000 (O)

adb shell su -c 'sha256sum /dev/block/by-name/init_boot_b'
# 36fbdb05a7649cae0dc147832d315a85446309856db7c7312d6b85a1a6e3c332  /dev/block/by-name/init_boot_b
```

说明：

- `adb shell su` 是交互式 root shell，进入后需要输入 `id` 才会输出；建议直接用 `adb shell su -c ...`。
- 主系统是 `user` build，`adb root` 仍可能失败；这不代表 KernelSU 没有生效。以 `su` 的结果为准。
- SELinux 保持 `Enforcing` 是正常状态。

## 其他 Root 方式（V1.5.25，B 槽）

本仓库以 KernelSU Next 为例记录本次 root 过程；`backup/V1.5.25/boot_b.img` 和 `backup/V1.5.25/init_boot_b.img` 同样是原厂镜像，可用于自行尝试其他 root 方案，例如 Magisk、APatch 或其他自行修补方案。

通用思路：

1. 在 PC 或设备上使用所选 root 工具修补对应的原厂镜像。不同方案的修补目标可能是 `init_boot_b.img`，也可能是 `boot_b.img`，请以该工具官方文档为准。
2. 通过 fastbootd 将修补结果刷入当前槽 `_b` 的对应分区。
3. 重启设备，按该方案的流程安装 manager 并配置 root 权限。

注意：

- 本仓库只提供 KernelSU Next 的修补产物和 APK，不提供 Magisk、APatch 等方案的补丁、APK，也不保证这些方案与本机固件兼容。
- 不要混用不同方案的修补结果，也不要刷入其他设备、其他固件版本或其他槽位的镜像。
- 刷写前请保留原厂备份；如果刷写失败，可按上文方法恢复 `init_boot_b.img`。

## 撤销 Root / 恢复原厂 init_boot（V1.5.25，B 槽）

使用 `backup/V1.5.25/init_boot_b.img` 恢复原厂镜像：

```bash
adb reboot bootloader
fastboot reboot fastboot
fastboot getvar is-userspace   # yes
fastboot flash init_boot_b backup/V1.5.25/init_boot_b.img
fastboot reboot
```

如刷写失败，不要再进行其他写入，先保留设备现状并检查 fastboot/fastbootd 模式和槽位。`backup/V1.5.25/` 中保留了原厂 `boot_b`、`init_boot_b` 和 `vbmeta_b`，可作为进一步恢复时的备份。

## 注意

- 这些镜像是特定设备、特定固件和特定槽位的备份，不能用于其他 RG DDS 固件版本或其他机型。
- 刷写 boot 链有变砖风险；请确认 bootloader 状态并保留原厂备份。
- 本仓库不包含 EDL/Firehose loader，也不保证可用于救援。
- KernelSU Next APK 的版权归其原作者所有；此处仅用于记录本次 root 所用版本。

## 致谢

感谢 [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next) 项目，以及 **DeepSeek V4.1 Flash 1214**。
