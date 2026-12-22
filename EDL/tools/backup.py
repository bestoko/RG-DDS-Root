"""Read RG DDS boot partitions over an existing Qualcomm 9008 serial port.
No storage writes. Uses bkerler/edl for the Sahara handshake and loader transfer.
"""
import argparse
import hashlib
from pathlib import Path
import struct
import sys
import time
from xml.etree import ElementTree as ET
import zlib

from serial import Serial
from serial.tools.list_ports import comports

HERE = Path(__file__).resolve().parent
FIREHOSE = HERE / "xbl_s_devprg_ns.melf"
SHA = "6965176655fa2f7b767b6a3a4ea1aea2a70e621ec4ac8bfc4b82ee47fccbe27b"
SECTOR = 4096
NAMES = ("boot", "init_boot", "vendor_boot", "vbmeta", "vbmeta_system",
         "dtbo", "recovery", "uefi", "abl", "xbl", "xbl_config", "imagefv")
ALLOWED = [f"{n}_{s}" for n in NAMES for s in "ab"]


def require(test, message):
    if not test:
        raise RuntimeError(message)


def receive(port, count):
    result = bytearray()
    while len(result) < count:
        chunk = port.read(min(524288, count - len(result)))
        require(chunk, "USB read timed out")
        result.extend(chunk)
    return result


class Link:
    def __init__(self, port):
        self.port = port

    def write(self, data, *args, **kwargs):
        n = self.port.write(data)
        require(n == len(data), "Short USB transfer")
        return n

    def usbread(self, size, *args, **kwargs):
        return bytes(receive(self.port, size))

    def read(self, *args, **kwargs):
        header = self.usbread(8)
        size = struct.unpack("<II", header)[1]
        require(8 <= size <= 4096, "Unexpected Sahara packet")
        return header + self.usbread(size - 8)


def load(port, source):
    sys.path.insert(0, str(source.resolve()))
    from edlclient.Library.sahara import sahara
    require(hashlib.sha256(FIREHOSE.read_bytes()).hexdigest() == SHA, "Loader mismatch")
    link = Link(port)
    client = sahara(link, 20)
    client.cmd_reset_state_machine()
    require(struct.unpack("<III", link.read()[:12]) == (1, 48, 3), "Expected Sahara v3")
    client.programmer = str(FIREHOSE)
    require(client.upload_loader(version=3) == "firehose", "Loader rejected")


def response(port):
    for _ in range(100):
        data = port.read_until(b"</data>", 8192)
        require(data.endswith(b"</data>"), "Incomplete Firehose response")
        node = ET.fromstring(data.strip()).find("response")
        if node is not None:
            require(node.get("value") == "ACK", "Firehose did not ACK")
            return node
    raise RuntimeError("No Firehose response")


def request(port, command):
    require(command.split()[0] in ("configure", "read", "power"), "Unsupported command")
    data = f'<?xml version="1.0" ?><data><{command} /></data>'.encode()
    require(port.write(data) == len(data), "Short command")
    return response(port)


def read(port, lun, start, sectors):
    require(lun in (0, 1, 2, 4) and 0 < sectors <= 2048 and start >= 0, "Invalid range")
    ack = request(port, f'read SECTOR_SIZE_IN_BYTES="4096" num_partition_sectors="{sectors}" '
                        f'physical_partition_number="{lun}" start_sector="{start}"')
    require(ack.get("rawmode") == "true", "No raw data")
    data = receive(port, SECTOR * sectors)
    require(response(port).get("rawmode") == "false", "Transfer incomplete")
    return data


def table(data):
    h = data[4096:8192]
    require(h[:8] == b"EFI PART", "Missing GPT")
    length, crc = struct.unpack_from("<II", h, 12)
    require(92 <= length <= SECTOR and zlib.crc32(h[:16]+bytes(4)+h[20:length]) == crc,
            "GPT header CRC failed")
    count, size, crc = struct.unpack_from("<III", h, 80)
    require(size == 128 and 0 < count <= 128 and struct.unpack_from("<Q", h, 72)[0] == 2,
            "Unexpected GPT format")
    entries = data[8192:8192+count*size]
    require(zlib.crc32(entries) == crc, "GPT entry CRC failed")
    result = {}
    for off in range(0, len(entries), size):
        name = entries[off+56:off+128].decode("utf-16le").rstrip("\0")
        if name in ALLOWED:
            start, end = struct.unpack_from("<QQ", entries, off+32)
            require(name not in result and start >= 6 and 0 <= end-start < 65536, "Unexpected partition")
            result[name] = (start, end-start+1)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edl", type=Path, help="Path to the bkerler/edl checkout")
    parser.add_argument("--out", type=Path, required=True, help="New backup directory")
    parser.add_argument("--reset", action="store_true", help="Reboot after successful reads")
    parser.add_argument("names", nargs="+", choices=ALLOWED)
    args = parser.parse_args()
    require(args.edl and (args.edl / "edlclient/Library/sahara.py").is_file(), "Check --edl")
    ports = [p.device for p in comports() if (p.vid, p.pid) == (0x05c6, 0x9008)]
    require(len(ports) == 1, "Connect exactly one RG DDS in 9008 mode")
    args.out.mkdir(parents=True, exist_ok=False)
    with Serial(ports[0], 115200, timeout=5, write_timeout=10) as port:
        load(port, args.edl)
        time.sleep(1)
        response_config = request(port, 'configure MemoryName="ufs" Verbose="0" '
                                        'MaxPayloadSizeToTargetInBytes="1048576" SkipStorageInit="0"')
        require(response_config.get("MemoryName", "").upper() == "UFS", "Not UFS")
        parts = {}
        for lun in (0, 1, 2, 4):
            for name, extent in table(read(port, lun, 0, 6)).items():
                require(name not in parts, "Duplicate partition name")
                parts[name] = (lun, *extent)
        require(set(args.names) <= parts.keys(), "Requested partition missing")
        for name in dict.fromkeys(args.names):
            lun, start, count = parts[name]
            target = args.out / (name + ".img")
            temp = target.with_suffix(".part")
            digest = hashlib.sha256()
            with temp.open("xb") as f:
                for offset in range(0, count, 2048):
                    data = read(port, lun, start+offset, min(2048, count-offset))
                    f.write(data)
                    digest.update(data)
            require(temp.stat().st_size == count*SECTOR, "Truncated image")
            temp.rename(target)
            line = f"{digest.hexdigest()}  {target.name}"
            print(line)
            with (args.out / "SHA256SUMS").open("a", encoding="ascii", newline="\n") as sums:
                print(line, file=sums)
        if args.reset:
            request(port, 'power value="reset"')


if __name__ == "__main__":
    main()
