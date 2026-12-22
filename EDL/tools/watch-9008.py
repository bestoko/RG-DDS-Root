"""Passive USB serial monitor for a manual cold-entry test. No port is opened."""
from serial.tools.list_ports import comports
from datetime import datetime
from pathlib import Path
import time,sys
log=Path(__file__).with_name("cold-entry.log")
def report(s):
 line=datetime.now().isoformat(timespec='milliseconds')+' '+s
 print(line,flush=True)
 with log.open('a',encoding='utf-8') as out:print(line,file=out)
def scan():
 return {(x.device,x.description) for x in comports() if (x.vid,x.pid)==(0x05c6,0x9008)}
def main():
 if scan():
  report('9008 already present; disconnect before testing.');return 2
 report('Monitoring 05C6:9008. No commands sent.')
 until=time.monotonic()+float(sys.argv[1] if len(sys.argv)>1 else 180)
 while time.monotonic()<until:
  found=scan()
  if found:
   report('9008 detected: '+str(sorted(found)));return 0
  time.sleep(.1)
 report('No 9008 serial port observed.');return 1
if __name__=='__main__':sys.exit(main())
