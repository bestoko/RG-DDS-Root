# RG DDS · 分区索引 / Partition index

[9008 使用说明](README.md) · [English guide](README.en.md) · [Release](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27) · [SHA-256 / bytes](partitions.json)

V1.6.27 运行于 A 槽。B 槽为更新后保留的旧组件，不能视为第二套可启动系统。相同内容通过 SHA-256 去重，文件名带 _ab 表示 A、B 读取结果相同。表中每行大小均按解包后的字节数计算。

Slot A ran V1.6.27. Slot B contains older components. An _ab filename means identical A/B dumps. Size is in uncompressed bytes. Always check the full digest in partitions.json.

**init_boot_a 是修补版。** [V1.6.27 原厂版 / stock](../backup/V1.6.27/init_boot_a.img) · [修补版 / patched](../patched/V1.6.27/kernelsu_next_patched_20261218_122521.img)

归档涵盖 73 个物理分区及 7 个已对照 OTA 目标哈希验证的逻辑镜像。未发布 userdata、设备身份、校准、授权、加密状态、启动标志、原始 GPT、日志、快照和 super 未分配空间。仅列出通用分区名称，不提供固定写入地址。

73 physical partition entries and 7 logical images verified against OTA target digests for the logical contents. No raw super, GPT, private storage, identifiers, calibration, licenses, slot state, logs or snapshot leftovers.

## Android 启动及恢复 / Boot and recovery

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `boot_a` | 100,663,296 | [boot_a.img](../backup/V1.6.27/boot_a.img) |
| `boot_b` | 100,663,296 | [boot_b.img](../backup/V1.5.25/boot_b.img) |
| `init_boot_a` | 8,388,608 | [kernelsu_next_patched_20261218_122521.img](../patched/V1.6.27/kernelsu_next_patched_20261218_122521.img) |
| `init_boot_b` | 8,388,608 | [init_boot_b.img](../backup/V1.5.25/init_boot_b.img) |
| `vendor_boot_a` | 100,663,296 | [vendor_boot_a.img.zst](../EDL/partitions/android/vendor_boot_a.img.zst) |
| `vendor_boot_b` | 100,663,296 | [vendor_boot_b.img.zst](../EDL/partitions/android/vendor_boot_b.img.zst) |
| `dtbo_a` | 37,748,736 | [dtbo_a.img.zst](../EDL/partitions/android/dtbo_a.img.zst) |
| `dtbo_b` | 37,748,736 | [dtbo_b.img.zst](../EDL/partitions/android/dtbo_b.img.zst) |
| `recovery_a` | 104,857,600 | [recovery_a.img.zst](../EDL/partitions/android/recovery_a.img.zst) |
| `recovery_b` | 104,857,600 | [recovery_b.img.zst](../EDL/partitions/android/recovery_b.img.zst) |
| `vbmeta_a` | 65,536 | [vbmeta_a.img](../backup/V1.6.27/vbmeta_a.img) |
| `vbmeta_b` | 65,536 | [vbmeta_b.img](../backup/V1.5.25/vbmeta_b.img) |
| `vbmeta_system_a` | 65,536 | [vbmeta_system_a.img.zst](../EDL/partitions/android/vbmeta_system_a.img.zst) |
| `vbmeta_system_b` | 65,536 | [vbmeta_system_b.img.zst](../EDL/partitions/android/vbmeta_system_b.img.zst) |

## 引导固件 / Boot chain

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `xbl_a` | 3,670,016 | [xbl_ab.img.zst](../EDL/partitions/boot-chain/xbl_ab.img.zst) |
| `xbl_b` | 3,670,016 | [xbl_ab.img.zst](../EDL/partitions/boot-chain/xbl_ab.img.zst) |
| `xbl_config_a` | 307,200 | [xbl_config_ab.img.zst](../EDL/partitions/boot-chain/xbl_config_ab.img.zst) |
| `xbl_config_b` | 307,200 | [xbl_config_ab.img.zst](../EDL/partitions/boot-chain/xbl_config_ab.img.zst) |
| `xbl_ramdump_a` | 2,097,152 | [xbl_ramdump_ab.img.zst](../EDL/partitions/boot-chain/xbl_ramdump_ab.img.zst) |
| `xbl_ramdump_b` | 2,097,152 | [xbl_ramdump_ab.img.zst](../EDL/partitions/boot-chain/xbl_ramdump_ab.img.zst) |
| `abl_a` | 1,048,576 | [abl_ab.img.zst](../EDL/partitions/boot-chain/abl_ab.img.zst) |
| `abl_b` | 1,048,576 | [abl_ab.img.zst](../EDL/partitions/boot-chain/abl_ab.img.zst) |
| `uefi_a` | 5,242,880 | [uefi_ab.img.zst](../EDL/partitions/boot-chain/uefi_ab.img.zst) |
| `uefi_b` | 5,242,880 | [uefi_ab.img.zst](../EDL/partitions/boot-chain/uefi_ab.img.zst) |
| `imagefv_a` | 2,097,152 | [imagefv_ab.img.zst](../EDL/partitions/boot-chain/imagefv_ab.img.zst) |
| `imagefv_b` | 2,097,152 | [imagefv_ab.img.zst](../EDL/partitions/boot-chain/imagefv_ab.img.zst) |
| `uefisecapp_a` | 2,097,152 | [uefisecapp_ab.img.zst](../EDL/partitions/boot-chain/uefisecapp_ab.img.zst) |
| `uefisecapp_b` | 2,097,152 | [uefisecapp_ab.img.zst](../EDL/partitions/boot-chain/uefisecapp_ab.img.zst) |
| `multiimgqti_a` | 32,768 | [multiimgqti_ab.img.zst](../EDL/partitions/boot-chain/multiimgqti_ab.img.zst) |
| `multiimgqti_b` | 32,768 | [multiimgqti_ab.img.zst](../EDL/partitions/boot-chain/multiimgqti_ab.img.zst) |
| `multiimgoem_a` | 32,768 | [multiimgoem_ab.img.zst](../EDL/partitions/boot-chain/multiimgoem_ab.img.zst) |
| `multiimgoem_b` | 32,768 | [multiimgoem_ab.img.zst](../EDL/partitions/boot-chain/multiimgoem_ab.img.zst) |

## 外设与通信 / Peripheral firmware

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `bluetooth_a` | 4,194,304 | [bluetooth_ab.img.zst](../EDL/partitions/firmware/bluetooth_ab.img.zst) |
| `bluetooth_b` | 4,194,304 | [bluetooth_ab.img.zst](../EDL/partitions/firmware/bluetooth_ab.img.zst) |
| `modem_a` | 367,001,600 | [modem_a.img.zst](../EDL/partitions/firmware/modem_a.img.zst) |
| `modem_b` | 367,001,600 | [modem_b.img.zst](../EDL/partitions/firmware/modem_b.img.zst) |
| `dsp_a` | 67,108,864 | [dsp_ab.img.zst](../EDL/partitions/firmware/dsp_ab.img.zst) |
| `dsp_b` | 67,108,864 | [dsp_ab.img.zst](../EDL/partitions/firmware/dsp_ab.img.zst) |
| `aop_a` | 524,288 | [aop_ab.img.zst](../EDL/partitions/firmware/aop_ab.img.zst) |
| `aop_b` | 524,288 | [aop_ab.img.zst](../EDL/partitions/firmware/aop_ab.img.zst) |
| `aop_config_a` | 524,288 | [aop_config_ab.img.zst](../EDL/partitions/firmware/aop_config_ab.img.zst) |
| `aop_config_b` | 524,288 | [aop_config_ab.img.zst](../EDL/partitions/firmware/aop_config_ab.img.zst) |
| `cpucp_a` | 1,048,576 | [cpucp_ab.img.zst](../EDL/partitions/firmware/cpucp_ab.img.zst) |
| `cpucp_b` | 1,048,576 | [cpucp_ab.img.zst](../EDL/partitions/firmware/cpucp_ab.img.zst) |
| `cpucp_dtb_a` | 65,536 | [cpucp_dtb_ab.img.zst](../EDL/partitions/firmware/cpucp_dtb_ab.img.zst) |
| `cpucp_dtb_b` | 65,536 | [cpucp_dtb_ab.img.zst](../EDL/partitions/firmware/cpucp_dtb_ab.img.zst) |
| `devcfg_a` | 131,072 | [devcfg_ab.img.zst](../EDL/partitions/firmware/devcfg_ab.img.zst) |
| `devcfg_b` | 131,072 | [devcfg_ab.img.zst](../EDL/partitions/firmware/devcfg_ab.img.zst) |
| `qupfw_a` | 81,920 | [qupfw_ab.img.zst](../EDL/partitions/firmware/qupfw_ab.img.zst) |
| `qupfw_b` | 81,920 | [qupfw_ab.img.zst](../EDL/partitions/firmware/qupfw_ab.img.zst) |
| `shrm_a` | 262,144 | [shrm_ab.img.zst](../EDL/partitions/firmware/shrm_ab.img.zst) |
| `shrm_b` | 262,144 | [shrm_ab.img.zst](../EDL/partitions/firmware/shrm_ab.img.zst) |

## 平台固件 / Platform firmware

vm-bootsys_b 保留了采集时的 Android sparse 格式与尾部填充，不能直接当作普通文件系统镜像。The B image retains its Android sparse header and partition padding.

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `vm-bootsys_a` | 563,200,000 | [vm-bootsys_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/vm-bootsys_a.img.zst) |
| `vm-bootsys_b` | 563,200,000 | [vm-bootsys_b.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/vm-bootsys_b.img.zst) |
| `pvmfw_a` | 1,048,576 | [pvmfw_ab.img.zst](../EDL/partitions/platform/pvmfw_ab.img.zst) |
| `pvmfw_b` | 1,048,576 | [pvmfw_ab.img.zst](../EDL/partitions/platform/pvmfw_ab.img.zst) |
| `hyp_a` | 8,388,608 | [hyp_ab.img.zst](../EDL/partitions/platform/hyp_ab.img.zst) |
| `hyp_b` | 8,388,608 | [hyp_ab.img.zst](../EDL/partitions/platform/hyp_ab.img.zst) |
| `tz_a` | 4,194,304 | [tz_ab.img.zst](../EDL/partitions/platform/tz_ab.img.zst) |
| `tz_b` | 4,194,304 | [tz_ab.img.zst](../EDL/partitions/platform/tz_ab.img.zst) |
| `keymaster_a` | 524,288 | [keymaster_ab.img.zst](../EDL/partitions/platform/keymaster_ab.img.zst) |
| `keymaster_b` | 524,288 | [keymaster_ab.img.zst](../EDL/partitions/platform/keymaster_ab.img.zst) |
| `featenabler_a` | 131,072 | [featenabler_ab.img.zst](../EDL/partitions/platform/featenabler_ab.img.zst) |
| `featenabler_b` | 131,072 | [featenabler_ab.img.zst](../EDL/partitions/platform/featenabler_ab.img.zst) |

## 共享分区 / Shared partitions

部分出厂预留分区读出为全零，仅供对照，不要用来清空设备。Some reserved partitions contain only zeros. Do not use them to erase device state.

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `toolsfv` | 1,048,576 | [toolsfv.img.zst](../EDL/partitions/shared/toolsfv.img.zst) |
| `storsec` | 131,072 | [storsec.img.zst](../EDL/partitions/shared/storsec.img.zst) |
| `qmcs` | 31,457,280 | [qmcs.img.zst](../EDL/partitions/shared/qmcs.img.zst) |
| `apdp` | 262,144 | [apdp.img.zst](../EDL/partitions/shared/apdp.img.zst) |
| `apdpb` | 262,144 | [apdpb.img.zst](../EDL/partitions/shared/apdpb.img.zst) |
| `cdt` | 131,072 | [cdt.img.zst](../EDL/partitions/shared/cdt.img.zst) |
| `dpm` | 8,192 | [dpm.img.zst](../EDL/partitions/shared/dpm.img.zst) |
| `mdcompress` | 20,971,520 | [mdcompress.img.zst](../EDL/partitions/shared/mdcompress.img.zst) |
| `tzsc` | 131,072 | [tzsc.img.zst](../EDL/partitions/shared/tzsc.img.zst) |

## 系统逻辑分区 / Logical images from super

system_a 需下载全部 23 卷，vendor_a 需全部 6 卷。Use every numbered part in order with tools/unpack.py.

| 分区 / Partition | Bytes | 文件 / File |
| --- | ---: | --- |
| `odm_a` | 1,531,904 | [odm_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/odm_a.img.zst) |
| `system_dlkm_a` | 12,353,536 | [system_dlkm_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/system_dlkm_a.img.zst) |
| `vendor_dlkm_a` | 105,926,656 | [vendor_dlkm_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/vendor_dlkm_a.img.zst) |
| `system_ext_a` | 506,060,800 | [system_ext_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/system_ext_a.img.zst) |
| `product_a` | 870,993,920 | [product_a.img.zst](https://github.com/bestoko/RG-DDS-Root/releases/download/edl-v1.6.27/product_a.img.zst) |
| `vendor_a` | 2,604,867,584 | [vendor_a.img.zst.001 … 006](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27) |
| `system_a` | 7,570,046,976 | [system_a.img.zst.001 … 023](https://github.com/bestoko/RG-DDS-Root/releases/tag/edl-v1.6.27) |
