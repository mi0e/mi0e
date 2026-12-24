# mi0e 主页部署

登录 mi0e，在 https://github.com/new 建名为 mi0e 的 Public 空仓库。不要添加 README、许可证或 .gitignore。若同名仓库已存在，请先克隆并合并文件，别强制推送。

解压后进入含 README.md 和 .github 的目录。Windows 下可在资源管理器地址栏输入 powershell 打开终端。安装并登录 Git 后依次执行以下命令。

```sh
git init -b main
git add .
git commit -m "Add rainy night profile"
git remote add origin https://github.com/mi0e/mi0e.git
git push -u origin main
```

也可以用 GitHub Desktop 克隆新建的空仓库，再复制解压后的所有内容（包括隐藏的 .github 目录）到克隆目录，提交并推送。确保 README.md 位于仓库根目录。

## 验证

1. 在 https://github.com/mi0e 查看主页。置顶项目沿用你原来的设置。仓库自带首次读取的真实数据，即使 Actions 尚未启动也能显示。
2. 到 https://github.com/mi0e/mi0e/actions 查看 Update radar。首次推送脚本时会触发，也可点 Run workflow 手动执行。展开日志核对四个数字。没有变化时会显示 No changes。
3. 每天北京时间 08:17 计划刷新，可能排队延迟。使用内置 GITHUB_TOKEN，无需填写密钥。公开仓库长期无活动时 GitHub 可能暂停定时任务，可在 Actions 重新启用。
4. 如看不到工作流，确认 .github/workflows/radar.yml 已上传且 Actions 启用。若写入被拒绝，检查仓库 Actions 权限及默认分支保护规则。接口失败时保留上一次图表。

## 统计口径

| 轴 | GitHub 公开数据 | 外圈参考值 |
| --- | --- | ---: |
| Coding | GitHub 提交搜索 author:mi0e 匹配的提交数，受默认分支与索引范围影响 | 2000 |
| Projects | mi0e 名下公开的非 Fork 仓库数，排除主页仓库 | 40 |
| Impact | 上述项目的 Star 总数 | 3000 |
| Collaboration | author:mi0e type:pr -user:mi0e 搜到的对外 PR 数，含未合并 | 40 |

标签显示原始计数。各轴半径采用 log(1+计数) / log(1+参考值)，在外圈封顶。参考值仅控制显示比例，不是能力评分或排名。提交搜索和 GitHub 贡献日历的统计范围不同。修改 scripts/update.py 可调整比例。技术栈图标来自 Devicon，许可见 assets/devicon-LICENSE.txt。中文简介用 Noto Sans CJK SC 转为轮廓，避免缺字。横幅循环播放，明暗主题自动切换下方信息图。

[GitHub 个人主页 README 说明](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)
