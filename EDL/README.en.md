# RG DDS · Qualcomm 9008 guide

[简体中文](README.md) · [Release](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27) · [Partition index](INDEX.md) · [Root instructions](../README.en.md)

Tested on ANBERNIC RG DDS, V1.6.27, Android 16, UFS. For ordinary root installation, follow the fastbootd instructions on the project home page. EDL can work when Android and Recovery are unavailable.

## Choose the right file

- **xbl_s_devprg_ns.melf** is the [Firehose programmer](tools/xbl_s_devprg_ns.melf). Get the [tools](tools/) or extract RG-DDS-9008-tools.zip from the release.
- **Stock init_boot** [before patching](../backup/V1.6.27/init_boot_a.img) matches the V1.6.27 OTA target digest.
- **KernelSU Next v3.4.2 init_boot** [with bundled LKM](../patched/V1.6.27/kernelsu_next_patched_20261218_122521.img) matches the running slot A readback.

> [!WARNING]
> Select by firmware version and active slot. The captured init_boot_a is patched. Slot B retained older components and failed to boot during testing. Do not switch slots to test these files. Modifying the logo inside signed UEFI may leave the device unbootable.

## Connect from power off

1. Charge the device. Use a reliable data cable and a trusted Qualcomm HS-USB QDLoader 9008 serial driver on Windows. Disconnect other Qualcomm devices and close other flashing clients.
2. Unplug and fully power down. **Hold both volume buttons while connecting USB to the computer.** Release when the port appears. The screens can stay black.
3. In Device Manager, look under Ports for Qualcomm HS-USB QDLoader 9008. The COM number varies. Run `python -m serial.tools.list_ports -v` to confirm `05C6:9008`. For passive monitoring, run `python tools/watch-9008.py 180` before connecting. Stop if the device shows Recovery, Fastboot, 900E or a driver error.

## Read boot partitions

Run PowerShell from EDL or the directory containing the extracted tools folder. Use Python 3.11 and Git. Choose a new backup directory outside this repository.

```powershell
python -m pip install pyserial colorama zstandard
git clone https://github.com/bkerler/edl.git "$HOME/rgdds-edl"
git -C "$HOME/rgdds-edl" checkout 2ce7cf2d8e7767e0d7f1bba9b25905a5095f85c4
Get-FileHash tools/xbl_s_devprg_ns.melf -Algorithm SHA256
```

Check that the programmer digest is `6965176655fa2f7b767b6a3a4ea1aea2a70e621ec4ac8bfc4b82ee47fccbe27b`. Only load trusted code onto your device.

```powershell
python tools/backup.py --edl "$HOME/rgdds-edl" --out "$HOME/RG-DDS-backup-01" --reset boot_a init_boot_a vendor_boot_a vbmeta_a boot_b init_boot_b vendor_boot_b vbmeta_b
```

The script loads the programmer via Sahara v3, checks UFS and GPT CRCs, reads the named partitions and saves SHA256SUMS. Run with -h for supported names. It has no storage write commands. The example covers eight partitions only. The underlying workflow was tested on hardware and the packaged script was checked offline.

With --reset, the tool requests a reboot only after all reads complete. If interrupted, discard incomplete .part files, let the client close, reconnect in 9008 and retry with a new directory. If a charging icon appears after reset, unplug and power on. Keep a second private copy of your verified backup.

## Extract archived images

See [INDEX.md](INDEX.md). Check each attachment against [RELEASE-SHA256SUMS](RELEASE-SHA256SUMS). Put partitions.json and all numbered pieces for the selected image in one download directory. Never flash a compressed file or an individual part. The helper validates the uncompressed length and SHA-256 before renaming the output.

```powershell
python tools/unpack.py system_a "$HOME/Downloads" "$HOME/system_a.img"
```

This is a reference archive. Do not erase the device, restore another unit’s GPT, NV or calibration data, or flash the entire set. [Virtual A/B](https://source.android.com/docs/core/ota/virtual_ab) can share storage between slots. Prefer verified backups from the same device and slot. A successful read does not establish that every write is supported.

Programmer from [DenrianWeiss/dds-linux](https://github.com/DenrianWeiss/dds-linux/tree/6a27a888b9e25040fc0470a70130cadaaee5e343/blob). Sahara support from [B. Kerler’s edl](https://github.com/bkerler/edl).
