# ANBERNIC RG DDS · Root

[简体中文](README.md) · **English**

Stock boot partitions, KernelSU Next patched images and official incremental OTA archives for the RG DDS.

> [!IMPORTANT]
> **To keep root, restore the stock `init_boot` on the running slot before installing the OTA.** Keep the device running through both steps. Reboot only after patching the target slot.

## V1.6.27 downloads

[Root downloads · Stock and patched init_boot](https://github.com/bestoko/RG-DDS-Root/releases/tag/root-v1.6.27-ksunext-v3.5.0)

> [!IMPORTANT]
> **Use the patched image and manager as a pair.** This V1.6.27 image goes with KernelSU Next v3.5.0 (33808). The manager communicates with the kernel module through UAPI. Updating only the APK can cause a UAPI mismatch, trigger a version warning and prevent root permission management. When upgrading, patch the stock `init_boot` for your firmware with the new manager or download its matching image.

Android 16 · KMI `android14-11` · KernelSU Next v3.5.0 (LKM)

| File | Purpose |
| --- | --- |
| [Stock init_boot_a.img](https://github.com/bestoko/RG-DDS-Root/releases/download/root-v1.6.27-ksunext-v3.5.0/RG-DDS-V1.6.27-init_boot-stock.img) | Restore stock or create your own patch |
| [Patched init_boot_a.img](https://github.com/bestoko/RG-DDS-Root/releases/download/root-v1.6.27-ksunext-v3.5.0/RG-DDS-V1.6.27-init_boot-KernelSU-Next-v3.5.0.img) | Boot and root verified on device |
| [boot_a.img](backup/V1.6.27/boot_a.img) · [vbmeta_a.img](backup/V1.6.27/vbmeta_a.img) | Stock partitions from the same build |
| [KernelSU Next APK](apk/v3.5.0/KernelSU_Next_v3.5.0_33808-release.apk) | Manager v3.5.0 (33808) |

The stock images were backed up from slot A after the OTA finished and before the first reboot. KernelSU Next generated the patch on the device. The flashed partition was read back and verified. Before flashing, confirm that the bootloader is unlocked and check the firmware version, target slot and [SHA-256 hashes](SHA256SUMS).

## Keep root through an incremental OTA

1. **Check the running slot.** Run `adb shell getprop ro.boot.slot_suffix`. This upgrade went from B to A. Check your device each time.
2. **Restore stock.** Back up the current image. Flash the stock `init_boot` for the installed build to the running slot and verify its hash by reading it back. Keep the current root session active.
3. **Install the OTA.** Pause at the reboot prompt. Confirm the update succeeded and back up the new stock images from the target slot.
4. **Patch the target slot.** Choose “Install to inactive slot (After OTA)” in KernelSU Next, or flash a patched `init_boot` for the new build to the target slot and verify the readback. Copying the file to the device alone does not flash it.
5. **Reboot and verify.** Check the new build and slot. Grant Shell root access and confirm that `adb shell su -c id` returns `uid=0(root)`.

> **Error 20 (`VALIDATE_SOURCE_HASH_ERROR`)?** On this device, the source hash still differed after using KSU’s “Restore stock image”. Restoring the original partition backup resolved the error.

## Flash KernelSU Next

These commands root the running system on an RG DDS with an unlocked bootloader. If an OTA is waiting for a reboot, use the update procedure above.

Back up your stock images first. Check the firmware and running slot from the repository root.

```bash
adb shell getprop ro.build.display.id
adb shell getprop ro.boot.slot_suffix
```

**Replace the placeholders manually before running the commands.**

- `Vx.x.xx` is the full firmware version from the first command, including the leading `V`.
- `SLOT` is the slot letter. Use `a` for `_a` or `b` for `_b`. For example, `init_boot_SLOT` becomes `init_boot_a`.
- Replace `kernelsu_next_patched_xxx.img` with the actual patched filename for your build. Verify the source slot and check `SHA256SUMS`.

Install the matching KernelSU Next manager. Run each line separately and wait for the device to reconnect after each mode change. Flashing directly from bootloader Fastboot returned `unknown command` on this device.

```bash
adb reboot bootloader
fastboot reboot fastboot
fastboot getvar is-userspace
fastboot getvar current-slot
```

Flash only if `is-userspace` returns `yes` and `current-slot` matches the slot recorded above.

```bash
fastboot flash init_boot_SLOT patched/Vx.x.xx/kernelsu_next_patched_xxx.img
```

Run `fastboot reboot` after a successful flash. If flashing fails, stop and check the mode, slot and image. After boot, grant Shell (`com.android.shell`) access under **Superuser** in KernelSU Next. Enable **Show system apps** if needed.

```bash
adb shell su -c id
adb shell su -c getenforce
adb shell su -c "grep -i kernelsu /proc/modules"
adb shell su -c "sha256sum /dev/block/by-name/init_boot_SLOT"
```

Check for `uid=0(root)`, `Enforcing` and a `Live` entry for `kernelsu`. Compare the partition hash with the patched image. Production builds may disable `adb root`, so verify access with `su -c id`.

## Other root methods

For Magisk or APatch, consult the project documentation to determine whether to patch `boot` or `init_boot`. Start with the stock image for the running build and slot. Flash the corresponding partition in fastbootd, then reboot after a successful flash and configure access.

This repository provides patches only for KernelSU Next. Other methods are untested on this device. Avoid stacking patches from different tools.

## Remove root / restore stock init_boot

This procedure applies when only `init_boot` was patched. If you modified other partitions such as `boot`, follow the original tool’s recovery instructions for those partitions.

Repeat the build and slot checks above, verify the stock image hash and enter fastbootd. Confirm `is-userspace=yes` and the correct slot. Use this command in place of the patched image command.

```bash
fastboot flash init_boot_SLOT backup/Vx.x.xx/init_boot_SLOT.img
```

Run `fastboot reboot` only after a successful flash. To keep root during an update, use the OTA procedure above.

## Archive

- **V1.5.25** · [Stock backups](backup/V1.5.25/) · [Patched image](patched/V1.5.25/). Slot B was running at the time. The old slot A build was unverified.
- **V1.5.25 → V1.6.27** · [OTA download and checksum](https://github.com/bestoko/RG-DDS-Root/releases/tag/ota-v1.5.25-to-v1.6.27) · [Source notes in Chinese](official-ota-archive/V1.5.25-to-V1.6.27/). The URL came from FotaApp’s update response. This incremental package cannot restore a full system.

Thanks to [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next) and DeepSeek V4.1 Flash 1214.

## Appendix · Qualcomm 9008 (EDL)

**Routine rooting uses fastbootd.** Use EDL for low-level backups or recovery when Android will not boot.

1. Install the Qualcomm 9008 serial driver on Windows. Unplug the RG DDS and power it off completely.
2. Hold **Volume Up and Volume Down** while connecting USB. Release both buttons when Device Manager shows **Qualcomm HS-USB QDLoader 9008** (`05C6:9008`). The screens may stay black.
3. Follow the guide below to load `xbl_s_devprg_ns.melf` and back up your own boot partitions with `backup.py`. Add `--reset` to reboot after a successful backup.

Do not switch slots to test boot. The older B slot failed to boot on the V1.6.27 test device.

[9008 guide](EDL/README.en.md) · [Partition index](EDL/INDEX.md) · [Release](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27)
