# PF113 amendment A2: worker start method (December 20, 2026, 17:2xZ)

A1's manifest (protocols/MANIFEST-PF113-A1.txt) is timestamped and stays unchanged. On the research PC, the installed
runner stopped in its synthetic test, before reading any data. The PC runs Python 3.14, which changed the default way
Linux starts worker processes from "fork" to "forkserver", so the test's fake node was not visible to the workers.
tools/pF113/full113.py now asks for "fork" explicitly in `cmd_scan`. That is the only change, and it is the setting
under which the code was tested. No analysis, check, threshold or convention changes. The test now also passes with
"forkserver" as the default.

The new manifest is protocols/MANIFEST-PF113-A2.txt: A1's file list plus this file. The runner checks against it, and
the analysis runs only through the run gate once A2's timestamp is in a Bitcoin block.
