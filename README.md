# ANBERNIC RG DDS · Root

**简体中文** · [English](README.en.md)

RG DDS 原厂启动分区、KernelSU Next 修补镜像与官方增量 OTA 归档。

> [!IMPORTANT]
> **保留 Root 升级时，先恢复当前槽的原厂 `init_boot`，再安装 OTA。** 恢复后和更新安装完成后都先不要重启，等目标槽修补成功再重启。

## V1.6.27 下载

[Root 专用下载 · 原厂与修补版 init_boot](https://github.com/bestoko/RG-DDS-Root/releases/tag/root-v1.6.27-ksunext-v3.5.0)

> [!IMPORTANT]
> **修补镜像和管理器请一一对应。** 本页的 V1.6.27 修补镜像请搭配 KernelSU Next v3.5.0（33808）。管理器通过 UAPI 与镜像中的内核模块通信。单独升级 APK 可能导致接口版本不匹配，出现“版本过低”提示，影响 Root 授权管理。升级时请用新版管理器重新修补同一固件的原厂 `init_boot`，或下载配套镜像。

Android 16 · KMI `android14-11` · KernelSU Next v3.5.0（LKM）

| 文件 | 用途 |
| --- | --- |
| [原厂 init_boot_a.img](https://github.com/bestoko/RG-DDS-Root/releases/download/root-v1.6.27-ksunext-v3.5.0/RG-DDS-V1.6.27-init_boot-stock.img) | 恢复原厂或自行修补 |
| [修补版 init_boot_a.img](https://github.com/bestoko/RG-DDS-Root/releases/download/root-v1.6.27-ksunext-v3.5.0/RG-DDS-V1.6.27-init_boot-KernelSU-Next-v3.5.0.img) | 已在实机验证启动和 Root 权限 |
| [boot_a.img](backup/V1.6.27/boot_a.img) · [vbmeta_a.img](backup/V1.6.27/vbmeta_a.img) | 同版本原厂分区备份 |
| [KernelSU Next APK](apk/v3.5.0/KernelSU_Next_v3.5.0_33808-release.apk) | 管理器 v3.5.0（33808） |

原厂镜像来自本机 OTA 安装完成、首次重启前的 A 槽。修补版由机上的 KernelSU Next 生成，刷入后已回读校验。写入前请确认引导加载程序已解锁，并核对固件版本、目标槽位和 [SHA-256](SHA256SUMS)。

## 保留 Root 安装增量 OTA

1. **确认槽位。** 用 `adb shell getprop ro.boot.slot_suffix` 查看当前槽。本次升级为 B → A，后续以设备实际状态为准。
2. **恢复原厂分区。** 备份当前镜像，将源版本对应的原厂 `init_boot` 写回当前槽，并回读核对哈希。保持当前 Root 会话。
3. **安装 OTA。** 系统提示重启时先停下，确认更新成功并备份目标槽的新版原厂镜像。
4. **修补目标槽。** 在 KernelSU Next 中选择「安装到未使用的槽位（OTA 后）」，或将匹配新版固件的修补镜像写入目标槽的 `init_boot` 并回读校验。仅复制文件到设备不会刷入分区。
5. **重启并验证。** 确认新版系统和槽位。给 Shell 授权后，运行 `adb shell su -c id`，确认返回 `uid=0(root)`。

> **遇到错误 20（`VALIDATE_SOURCE_HASH_ERROR`）？** 本机使用 KSU「恢复原厂镜像」后，源分区哈希仍不匹配。写回升级前保存的原厂镜像后，OTA 校验通过。

## 刷入 KernelSU Next

适用于引导加载程序已解锁的 RG DDS。以下命令用于当前系统。若 OTA 已安装、正等待重启，请按前面的升级流程操作。

先备份原厂镜像，在仓库根目录查询固件版本和当前槽位。

```bash
adb shell getprop ro.build.display.id
adb shell getprop ro.boot.slot_suffix
```

**命令中的占位符需手动替换。**

- `Vx.x.xx` 为第一条命令返回的完整固件版本，保留开头的 `V`。
- `SLOT` 为槽位字母。返回 `_a` 就填 `a`，返回 `_b` 就填 `b`。例如 `init_boot_SLOT` 替换为 `init_boot_a`。
- `kernelsu_next_patched_xxx.img` 替换为该版本目录下的实际修补文件名。核对来源槽位和 `SHA256SUMS`。

安装配套的 KernelSU Next 管理器。逐行执行以下命令进入 fastbootd，每次切换模式后等待设备重新连接。本机在引导加载程序的 Fastboot 模式下直接刷写曾返回 `unknown command`。

```bash
adb reboot bootloader
fastboot reboot fastboot
fastboot getvar is-userspace
fastboot getvar current-slot
```

确认 `is-userspace` 返回 `yes` 且 `current-slot` 与之前记录的槽位一致，再刷入修补镜像。

```bash
fastboot flash init_boot_SLOT patched/Vx.x.xx/kernelsu_next_patched_xxx.img
```

刷写成功后执行 `fastboot reboot`。若失败，停止写入并检查模式、槽位和镜像。开机后在 KernelSU Next「超级用户」中授权 Shell（`com.android.shell`），必要时开启「显示系统应用」。

```bash
adb shell su -c id
adb shell su -c getenforce
adb shell su -c "grep -i kernelsu /proc/modules"
adb shell su -c "sha256sum /dev/block/by-name/init_boot_SLOT"
```

确认输出包含 `uid=0(root)`、`Enforcing` 和处于 `Live` 状态的 `kernelsu`，并将分区哈希与修补镜像比对。正式系统可能禁用 `adb root`，请用 `su -c id` 验证。

## 其他 Root 方式

使用 Magisk 或 APatch 前，先按对应项目文档确认修补目标是 `boot` 还是 `init_boot`。从当前固件和槽位的原厂镜像开始修补，通过 fastbootd 写入对应分区，成功后重启并配置权限。

本仓库仅提供 KernelSU Next 修补镜像。其他方案未经本机验证，请勿叠加不同工具的补丁。

## 撤销 Root / 恢复原厂 init_boot

仅适用于只修补了 `init_boot` 的情况。若还修改过 `boot` 等分区，请按原工具说明恢复对应分区。

按上文重新确认版本和槽位，核对原厂镜像哈希并进入 fastbootd。确认 `is-userspace=yes` 和槽位无误后，用以下命令替代刷入修补镜像的命令。

```bash
fastboot flash init_boot_SLOT backup/Vx.x.xx/init_boot_SLOT.img
```

仅在刷写成功后执行 `fastboot reboot`。若要保留 Root 升级，请使用前面的 OTA 流程。

## 历史归档

- **V1.5.25** · [原厂备份](backup/V1.5.25/) · [修补镜像](patched/V1.5.25/) · 当时运行 B 槽，旧 A 槽版本未单独验证。
- **V1.5.25 → V1.6.27** · [OTA 下载与校验](https://github.com/bestoko/RG-DDS-Root/releases/tag/ota-v1.5.25-to-v1.6.27) · [来源记录](official-ota-archive/V1.5.25-to-V1.6.27/)。下载地址提取自 FotaApp 的更新响应，仅适用于增量升级，无法用于全量恢复。

感谢 [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next) 与 DeepSeek V4.1 Flash 1214。

## 附录：高通 9008（EDL）简明用法

**常规 Root 直接使用 fastbootd 即可。** 需要底层备份或系统无法启动时，再考虑使用 9008。

1. 在 Windows 安装高通 9008 串口驱动，拔掉 USB 线，将 RG DDS 完全关机。
2. **同时按住音量＋和音量－，接入 USB。** 设备管理器出现 **Qualcomm HS-USB QDLoader 9008**（`05C6:9008`）后松手。此时掌机可能保持黑屏。
3. 按下方指南运行 `backup.py`，加载 `xbl_s_devprg_ns.melf` 并备份本机启动分区。加上 `--reset` 可在备份成功后自动重启。

不要随意切槽测试。V1.6.27 实机切到旧 B 槽后曾无法正常启动。

[9008 使用说明](EDL/README.md) · [分类分区索引](EDL/INDEX.md) · [Release](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27)
