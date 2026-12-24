import subprocess

GITHUB_TOKEN = "ghp_FakeToken1234567890abcdefABCDEF12345"

def ping(host):
    subprocess.run("ping -c 1 " + host, shell=True)
