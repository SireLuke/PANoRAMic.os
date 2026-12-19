"""Windows x64 only. Feed pinned, synchronous SAPADAL code after job assignment."""
import ctypes as c
from ctypes import wintypes as w
import os
import subprocess
import time


class Limits(c.Structure):
    _fields_ = [("per_process", c.c_int64), ("per_job", c.c_int64),
                ("flags", w.DWORD), ("min_ws", c.c_size_t), ("max_ws", c.c_size_t),
                ("active", w.DWORD), ("affinity", c.c_size_t), ("priority", w.DWORD),
                ("scheduling", w.DWORD), ("io", c.c_uint64 * 6),
                ("process_memory", c.c_size_t), ("job_memory", c.c_size_t),
                ("process_peak", c.c_size_t), ("job_peak", c.c_size_t)]


def execute(node, code, limits):
    if os.name != "nt" or c.sizeof(Limits) != 144:
        raise OSError("requires Windows x64 job limits")
    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.restype = w.HANDLE
    job = w.HANDLE(kernel.CreateJobObjectW(None, None))
    if not job.value:
        raise c.WinError(c.get_last_error())
    started = time.monotonic()
    info = Limits(flags=0x2000 | 0x200 | 0x8, active=1, job_memory=limits["job_bytes"])
    try:
        if not kernel.SetInformationJobObject(job, 9, c.byref(info), c.sizeof(info)):
            raise c.WinError(c.get_last_error())
        # No inherited NODE_OPTIONS, preload modules, credentials or file outputs.
        with subprocess.Popen([node, "--permission", "--no-warnings", "-"],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, env={"SystemRoot": os.environ["SystemRoot"]},
                              creationflags=subprocess.CREATE_NO_WINDOW) as child:
            try:
                if not kernel.AssignProcessToJobObject(job, w.HANDLE(int(child._handle))):
                    raise c.WinError(c.get_last_error())
                remaining = limits["seconds_per_attempt"] - (time.monotonic() - started)
                try:
                    raw, _ = child.communicate(code, timeout=max(0, remaining))
                    failure = "worker exit" if child.returncode else None
                except subprocess.TimeoutExpired:
                    child.kill()
                    raw, _ = child.communicate()
                    failure = "timeout"
                if not kernel.QueryInformationJobObject(job, 9, c.byref(info), c.sizeof(info), None):
                    raise c.WinError(c.get_last_error())
                elapsed = time.monotonic() - started
                if elapsed > limits["seconds_per_attempt"]:
                    failure = "timeout"
                return raw, dict(seconds=elapsed, peak_job_bytes=info.job_peak,
                                 exit_code=child.returncode, failure=failure)
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        kernel.CloseHandle(job)
