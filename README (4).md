# Q1 — Linux System Profile and Commands

This section documents basic Linux commands and provides a reproducible way to save system information.

## Commands to run

Open a Linux terminal (for example, Ubuntu in WSL) and run:

```bash
pwd
whoami
date
uname -a
cat /etc/os-release
hostname
uptime
df -h
free -h
ls -la
```

## Save command outputs

From the repository's parent directory, run:

```bash
mkdir -p Linux
{
  echo "===== Current directory ====="; pwd
  echo "===== Current user ====="; whoami
  echo "===== Date ====="; date
  echo "===== Kernel ====="; uname -a
  echo "===== Operating system ====="; cat /etc/os-release
  echo "===== Hostname ====="; hostname
  echo "===== Uptime ====="; uptime
  echo "===== Disk usage ====="; df -h
  echo "===== Memory ====="; free -h
  echo "===== Directory listing ====="; ls -la
} > Linux/system_profile.txt 2>&1
```

## Command explanations

| Command | Purpose |
|---|---|
| `pwd` | Prints the current working directory |
| `whoami` | Displays the current username |
| `date` | Displays the system date and time |
| `uname -a` | Shows kernel and system information |
| `cat /etc/os-release` | Shows Linux distribution details |
| `hostname` | Displays the computer's host name |
| `uptime` | Shows how long the system has been running |
| `df -h` | Shows disk space in readable units |
| `free -h` | Shows memory usage in readable units |
| `ls -la` | Lists files, including hidden files, with details |

**Evidence to add:** Save your real output as `system_profile.txt` and add a screenshot of your terminal to `../Screenshots/linux-commands.png`.
