# Build logs 2026-12-04 (T610/T600 hypervisor USB)
- v3: zero-touch ISO dd + T600-POST finalize (MBR repaired). No server logs returned (booted HDD manual install).
- v4: added preseed early_command + late log copy + install.sh trap + collect-now.sh; rebuilt ISO, dd'd to PNY, finalized.
- USB was in server overnight; no installer-early/installer-late logs appeared on T600-POST => BIOS never executed USB bootloader (booted existing HDD install).
- Raw disk scan confirmed v4 preseed early_command present on USB.
- Next: F11 one-time boot menu -> Hard Drives/USB HDD; if no boot, check BIOS USB emulation/port/iDRAC SEL logs.
