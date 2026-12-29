# Linux 基础排查与 Windows 环境差异记录

## 1. 进程管理
### 在真实 Linux 服务器（Ubuntu/CentOS）上：
- `pgrep -af uvicorn`：查找进程名及详细参数。
- `kill -9 <PID>`：强制杀掉指定进程。

### 在 Windows 本地（Git Bash / PowerShell）平替：
- **查进程**：`ps -W | grep python` 或 `netstat -ano | findstr :8000`
- **杀进程**：`taskkill //F //PID <PID>` （如果是当前终端放后台的，直接 `kill %1`）

## 2. 日志排查（跨平台通用）
- `uv run uvicorn ai_app_sandbox.main:app > app.log 2>&1 &`：后台运行服务并将标准输出和错误输出重定向到日志文件。
- `tail -f app.log`：实时动态查看日志（排查线上问题必用）。
- `grep "ERROR" app.log`：过滤包含 ERROR 关键字的日志行。

---

## 🚨 踩坑记录（Windows Git Bash 环境实录）

### 坑 1：找不到 pgrep 命令 & 杀不掉进程
- **现象**：执行 `pgrep -af uvicorn` 报错 `command not found`；执行 `kill -9` 报错 `No such process`。
- **原因**：Git Bash 是轻量级模拟器，没有内置原生 Linux 的进程管理工具，且底层 Windows 进程隔离，Bash 的 kill 无法跨系统杀底层 Python 进程。
- **解决**：使用 Windows 原生的 `netstat -ano | findstr :端口号` 查 PID，再用 `taskkill //F //PID <PID>` 强杀。

### 坑 2：端口被占用 (winerror 10048)
- **现象**：启动 uvicorn 时报错 `[winerror 10048] 通常每个套接字地址只允许使用一次`。
- **原因**：残留的 Python 进程死锁了 8000 端口。
- **解决**：用上述的 `netstat` 查出 PID，`taskkill` 强杀后重启服务。

### 坑 3：chmod 权限修改未生效
- **现象**：在 Git Bash 中执行 `chmod 755 test_script.sh` 后，`ls -l` 显示的权限依然是 `-rw-r--r--`。
- **原因**：Windows NTFS 文件系统不支持 Unix 权限位（chmod 只是模拟）；且 Windows 下 Git 的 `core.filemode` 默认为 `false`，会忽略权限变化。
- **解决**：在仓库下执行 `git config --local core.filemode true`，然后用 `git update-index --chmod=+x test_script.sh` 显式标记。