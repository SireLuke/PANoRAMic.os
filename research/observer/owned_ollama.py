"""Windows process-tree containment for an observer-owned loopback server."""
import ctypes as c
from ctypes import wintypes as w
import os
from pathlib import Path
import socket
import subprocess
import time

from observer import DIGEST, MODEL, request, require, unique_json


class BasicLimits(c.Structure):
    _fields_ = [("process_time", c.c_longlong), ("job_time", c.c_longlong), ("flags", w.DWORD),
                ("min_working_set", c.c_size_t), ("max_working_set", c.c_size_t),
                ("active_limit", w.DWORD), ("affinity", c.c_size_t), ("priority", w.DWORD), ("scheduling", w.DWORD)]


class ExtendedLimits(c.Structure):
    _fields_ = [("basic", BasicLimits), ("io", c.c_ulonglong * 6), ("process_memory", c.c_size_t),
                ("job_memory", c.c_size_t), ("peak_process_memory", c.c_size_t), ("peak_job_memory", c.c_size_t)]


class MemoryStatus(c.Structure):
    _fields_ = [("size", w.DWORD), ("load", w.DWORD), ("physical_total", c.c_ulonglong),
                ("physical_available", c.c_ulonglong), ("page_total", c.c_ulonglong),
                ("page_available", c.c_ulonglong), ("virtual_total", c.c_ulonglong),
                ("virtual_available", c.c_ulonglong), ("extended_virtual", c.c_ulonglong)]


def kernel_api():
    kernel = c.WinDLL("kernel32", use_last_error=True)
    interfaces = {
        "CreateJobObjectW": ([w.LPVOID, w.LPCWSTR], w.HANDLE),
        "SetInformationJobObject": ([w.HANDLE, c.c_int, w.LPVOID, w.DWORD], w.BOOL),
        "AssignProcessToJobObject": ([w.HANDLE, w.HANDLE], w.BOOL),
        "QueryInformationJobObject": ([w.HANDLE, c.c_int, w.LPVOID, w.DWORD, w.LPVOID], w.BOOL),
        "TerminateJobObject": ([w.HANDLE, w.UINT], w.BOOL),
        "CloseHandle": ([w.HANDLE], w.BOOL),
        "OpenProcess": ([w.DWORD, w.BOOL, w.DWORD], w.HANDLE),
        "GlobalMemoryStatusEx": ([w.LPVOID], w.BOOL),
    }
    for name, (args, result) in interfaces.items():
        method = getattr(kernel, name)
        method.argtypes, method.restype = args, result
    return kernel


def checked(ok):
    if not ok:
        raise c.WinError(c.get_last_error())


def physical_available():
    status = MemoryStatus()
    status.size = c.sizeof(status)
    checked(kernel_api().GlobalMemoryStatusEx(c.byref(status)))
    return status.physical_available


class Job:
    def __init__(self, args, env=None):
        self.api = kernel_api()
        self.handle = self.api.CreateJobObjectW(None, None)
        checked(self.handle)
        self.process = None
        try:
            limits = ExtendedLimits()
            limits.basic.flags = 0x2000 | 0x200 | 0x8  # kill on close, job memory, active processes
            limits.job_memory = 12 * 1024**3
            limits.basic.active_limit = 8
            checked(self.api.SetInformationJobObject(self.handle, 9, c.byref(limits), c.sizeof(limits)))
            self.process = subprocess.Popen(args, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                            stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
            child = self.api.OpenProcess(0x0101, False, self.process.pid)
            checked(child)
            try:
                checked(self.api.AssignProcessToJobObject(self.handle, child))
            finally:
                self.api.CloseHandle(child)
        except BaseException:
            if self.process is not None and self.process.poll() is None:
                self.process.kill()
                self.process.wait(timeout=5)
            self.api.CloseHandle(self.handle)
            raise

    def peak(self):
        limits = ExtendedLimits()
        checked(self.api.QueryInformationJobObject(self.handle, 9, c.byref(limits), c.sizeof(limits), None))
        return limits.peak_job_memory

    def close(self):
        try:
            checked(self.api.TerminateJobObject(self.handle, 91))
        finally:
            self.api.CloseHandle(self.handle)
        self.process.wait(timeout=5)


def snapshot(port):
    tags = unique_json(request(port, "/api/tags"))["models"]
    model = next((m for m in tags if m["name"] == MODEL and m["digest"] == DIGEST), None)
    require(model is not None, "pinned local model unavailable")
    version = unique_json(request(port, "/api/version"))["version"]
    running = unique_json(request(port, "/api/ps"))["models"]
    return dict(size=model["size"], version=version, loaded=running)


def existing_idle():
    state = snapshot(11434)
    require(not state["loaded"], "existing Ollama has a loaded model")
    return state


class OwnedOllama:
    def __init__(self, executable, models, deadline):
        require(executable.is_file() and models.is_dir(), "existing Ollama executable or model store missing")
        with socket.socket() as reserved:
            reserved.bind(("127.0.0.1", 0))
            self.port = reserved.getsockname()[1]
        env = dict(os.environ, OLLAMA_HOST=f"127.0.0.1:{self.port}", OLLAMA_MODELS=str(models),
                   OLLAMA_NO_CLOUD="1", OLLAMA_NOPRUNE="1", OLLAMA_NUM_PARALLEL="1", OLLAMA_MAX_LOADED_MODELS="1")
        self.job = Job([str(executable), "serve"], env)
        try:
            # No inference requests are issued until after job assignment.
            ready_by = min(deadline, time.monotonic() + 20)
            while True:
                require(self.job.process.poll() is None and time.monotonic() < ready_by, "owned Ollama failed to become ready")
                try:
                    state = snapshot(self.port)
                    break
                except OSError:
                    time.sleep(0.2)
            require(not state["loaded"], "new Ollama process is not idle")
            self.state = state
        except BaseException:
            self.job.close()
            raise

    def close(self):
        self.job.close()
