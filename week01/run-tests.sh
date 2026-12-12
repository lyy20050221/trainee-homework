#!/usr/bin/env bash
cd /d/Documents/qwen-agent/tQjremjlvX/default/trainee-homework/week01 || exit 1
echo "===== 测试4: 空目录 ====="
mkdir -p empty
./count_txt.sh empty
echo "退出码=$?"
echo
echo "===== 测试5: 路径不存在 ====="
./count_txt.sh nope
echo "退出码=$?"
echo
echo "===== 测试6: 传文件而非目录 ====="
./count_txt.sh count_txt.sh
echo "退出码=$?"
echo
echo "===== 测试7: 用 sh 调用（兼容性）====="
sh count_txt.sh t | head -2
echo "退出码=$?"
echo
echo "===== 清理测试数据，只留作业文件 ====="
rm -rf t empty
ls -la
echo "ALL TESTS DONE"
