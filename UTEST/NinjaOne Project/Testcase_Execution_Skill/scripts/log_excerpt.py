#!/usr/bin/env python3
"""Trích các dòng log NinjaOne Agent quan trọng cho bằng chứng scheduling / missed run / reboot.

Usage:
  python3 -I log_excerpt.py <agent.log> [agent2.log ...] [--kind scan|update|both] [--since HH:MM:SS]
In ra stdout; redirect vào StepN_log_excerpt.txt rồi đính kèm cùng log gốc (KHÔNG nén).

Pattern bám theo log thật (agent 17.0.x, Windows):
  - "Next Scheduled 3ppScanTime / 3ppUpdateTime / nextScanTime / nextUpdateTime ... expected at: <epoch> (<UTC>)"
  - "Should Make Up Missed Schedules: Enabled[..] Updates[..] Scans[..]"
  - "Missed schedule for ... by more than five minutes..."
  - "Make up missed schedule ... Will attempt to run."  /  "Not making up missed schedule ..., will compute next time."
  - "Created Job: [AGTJOB:...SoftwarePatchMgmt...]"
  - Reboot: "Detected Pending Reboot", "OS Reboot required", "First run after reboot detected", "WPM TRACING: Writing SUBMIT.*"
  - Mac: "scan_should_start[", "apply_should_start[", "Running a scheduled", "Dump patch schedule time info"
Các dòng JSON khổng lồ (Body:/Response is/Mapping:/QVariant) bị loại.
"""
import re, sys

BASE = [r'Should Make Up Missed Schedules', r'Missed schedule for', r'aking up missed schedule',
        r'Make up missed schedule', r'Created Job', r'Detected Pending Reboot', r'OS Reboot required',
        r'Previous pending reboot', r'First run after reboot detected', r'WPM TRACING: Writing',
        r'scan_should_start\[', r'apply_should_start\[', r'Running a scheduled', r'Dump patch schedule time info',
        r'status\[COMPLETED\]', r'No pending reboot found']
KIND = {'scan': [r'Next Scheduled (3ppScanTime|nextScanTime|nextOSScanTime|next3PPScanTime)'],
        'update': [r'Next Scheduled (3ppUpdateTime|nextUpdateTime|nextOSApplyTime|next3PPApplyTime)']}
NOISE = re.compile(r'Body:|Response is|Mapping:|QVariant|Saving WPM Patching Policy|STATIC DATA|Request:')

def main():
    a = sys.argv[1:]
    kind = 'both'; since = None
    if '--kind' in a:
        i = a.index('--kind'); kind = a[i + 1]; del a[i:i + 2]
    if '--since' in a:
        i = a.index('--since'); since = a[i + 1]; del a[i:i + 2]
    pats = BASE + (KIND['scan'] + KIND['update'] if kind == 'both' else KIND[kind])
    rx = re.compile('|'.join(pats))
    for f in a:
        print(f'== {f.split("/")[-1]}')
        jobs = 0
        with open(f, errors='ignore') as fh:
            for line in fh:
                if NOISE.search(line) or not rx.search(line):
                    continue
                if since and line[:8] < since:
                    continue
                jobs += 'Created Job' in line
                print(line.rstrip()[:260])
        print(f'-- Created Job count: {jobs}\n')

if __name__ == '__main__':
    main()
