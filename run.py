import subprocess

GITHUB_TOKEN = "ghp_SnxrGbxra1234567890nopqrsNOPQRS12345"

def ping(host):
    subprocess.run("ping -c 1 " + host, shell=True)
