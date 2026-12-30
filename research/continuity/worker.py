"""Windows x64 only. Feed pinned, synchronous SAPADAL code after job assignment."""
import ctypes as c
from ctypes import wintypes as w
import os
import subprocess
from threading import Thread
import time

from assurance import OUTPUT_LIMIT


class Limits(c.Structure):
    _fields_ = [("per_process", c.c_int64), ("per_job", c.c_int64),
                ("flags", w.DWORD), ("min_ws", c.c_size_t), ("max_ws", c.c_size_t),
                ("active", w.DWORD), ("affinity", c.c_size_t), ("priority", w.DWORD),
                ("scheduling", w.DWORD), ("io", c.c_uint64 * 6),
                ("process_memory", c.c_size_t), ("job_memory", c.c_size_t),
                ("process_peak", c.c_size_t), ("job_peak", c.c_size_t)]


def collect(child, code, deadline):
    """Keep at most an output limit plus one overflow byte while the job runs."""
    received = []
    errors = []

    def transmit():
        try:
            with child.stdin as stream:
                stream.write(code)
        except BrokenPipeError:
            pass
        except OSError as error:
            errors.append(error)

    def receive():
        try:
            received.append(child.stdout.read(OUTPUT_LIMIT + 1))
        except OSError as error:
            errors.append(error)

    writer = Thread(target=transmit)
    reader = Thread(target=receive)
    reader.start()
    writer.start()
    def remaining():
        return max(0, deadline - time.monotonic())
    failure = None
    try:
        reader.join(remaining())
        if reader.is_alive():
            failure = "timeout"
        elif received and len(received[0]) > OUTPUT_LIMIT:
            failure = "output limit"
        elif not errors:
            try:
                child.wait(timeout=remaining())
            except subprocess.TimeoutExpired:
                failure = "timeout"
    finally:
        if child.poll() is None:
            try:
                child.kill()
            except ProcessLookupError:
                pass
        child.wait()
        reader.join()
        writer.join()
    if errors and failure is None:
        raise errors[0]
    return (received[0] if received else b""), failure or ("worker exit" if child.returncode else None)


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
                raw, failure = collect(child, code, started + limits["seconds_per_attempt"])
                if not kernel.QueryInformationJobObject(job, 9, c.byref(info), c.sizeof(info), None):
                    raise c.WinError(c.get_last_error())
                elapsed = time.monotonic() - started
                if failure != "output limit" and elapsed > limits["seconds_per_attempt"]:
                    failure = "timeout"
                return raw, dict(seconds=elapsed, peak_job_bytes=info.job_peak,
                                 exit_code=child.returncode, failure=failure)
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        kernel.CloseHandle(job)
