# roma-exceldata 检查说明

在仓库根目录使用 Python 3 运行以下命令。

```sh
python3 -B tools/check.py quick
python3 -B tools/check.py full
```

快速检查验证工作簿必需文件、工作表和 ZIP 校验和，完整检查还会解析 XML 和关系文件。两者都跳过以 `~$` 开头的临时文件。另需在 Roma 验证业务数据与引用关系。

DevNorm 命令见 `.devnorm/config.json`。可选的 `.githooks/pre-commit` 只检查暂存快照，执行 `quick`。先检查 `git config --get core.hooksPath` 和现有钩子，确认没有冲突后可用 `git config --local core.hooksPath .githooks` 启用。
