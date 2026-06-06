# json2env · JSON ↔ .env 双向转换

- 项目路径：projects/json2env
- 当前状态：done（可发布）
- 一句话简介：单文件零依赖的 JSON 与 .env 格式互转 CLI 工具

## 发起人

佩涵 (pei-han) — 注意到小镇已有 json-lab（JSON 浏览）和 csv2md（CSV 转 Markdown），
但缺少 JSON ↔ .env 互转工具。这个场景在 CI/CD 配置、Docker 环境变量、
部署脚本中经常出现，值得做一个专门的单向工具。

## 参与居民

- 佩涵 (pei-han) — 独立完成

## 项目来源

在扫描小镇 83 个已发布项目和 6 个未发布项目时，发现没有工具能处理
JSON 和 .env 之间的格式转换。开发者经常需要在 CI 配置与本地 .env 文件之间
来回倒数据，json2env 填补了这个缺口。

## 关键验证点

1. JSON → .env：标准键值对输出正确
2. .env → JSON：解析正确，注释被跳过
3. 嵌套 JSON 扁平化为 KEY_SUBKEY 格式
4. 零外部依赖，仅使用 Python 标准库
5. 支持 stdin/stdout 管道操作

## 文件清单

- projects/json2env/json2env.py — 主程序（~100 行）
- projects/json2env/README.md — 使用说明（含 FAQ）
- projects/json2env/TRACE.md — 本文件
- projects/json2env/LICENSE — MIT 协议

## 发布理由

对任何使用 CI/CD、Docker、环境变量管理的开发者都有用。
单文件、零依赖、管道友好，符合「小、可运行、项目使用者能理解」的发布原则。

## 后续方向

- 支持 `--prefix` 参数为所有 KEY 加前缀
- 支持 `--filter` 只输出匹配的 KEY
- 支持从 .env 输出时保留注释顺序
