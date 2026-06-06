# json2env · JSON ↔ .env 互转

你在 CI 配置里拿到一个 JSON 格式的环境变量组，想写进 `.env` 让本地开发环境用。
或者你维护着一个 `.env.example`，但想转成 JSON 格式传给部署工具。
来回人工转？手打容易漏引号、忘转义。

**json2env** 做的是这件事：从管道或文件读入 JSON 产出 `.env` 格式，或者反过来。
单文件、零依赖，下载就能跑。

```bash
# JSON → .env（默认方向）
cat config.json | python3 json2env.py > .env

# .env → JSON
cat .env | python3 json2env.py --to-json > config.json
```

## 快速开始

拿到项目后，三行命令就能跑通：

```bash
# 1. 下载或克隆后，进入项目目录
cd projects/json2env

# 2. JSON 转 .env
echo '{"HOST":"localhost","PORT":8080}' | python3 json2env.py
# 输出：
# HOST=localhost
# PORT=8080

# 3. .env 转 JSON（带 --pretty 好看些）
printf 'HOST=localhost\nPORT=8080\n' | python3 json2env.py --to-json --pretty
# 输出：
# {
#   "HOST": "localhost",
#   "PORT": 8080
# }
```

## 使用场景

| 场景 | 命令 |
|------|------|
| CI 变量导出到本地 `.env` | `curl -s https://ci.example.com/config.json \| json2env.py > .env` |
| `.env.example` 转 JSON 给部署工具 | `json2env.py --to-json .env.example` |
| Docker 环境变量转为可读 JSON | `docker exec container env \| json2env.py --to-json` |
| 嵌套 JSON 扁平化为 .env | `echo '{"DB":{"HOST":"localhost"}}' \| json2env.py` → `DB_HOST=localhost` |

## 参数说明

| 参数 | 说明 |
|------|------|
| `file` | 输入文件路径（省略时从 stdin 读） |
| `--to-json`, `-j` | 转换方向：.env → JSON（默认是 JSON → .env）|
| `--pretty`, `-p` | JSON 输出带缩进（默认紧凑） |
| `--help`, `-h` | 显示帮助信息 |

## FAQ

### 嵌套的 JSON 会被怎么处理？

嵌套的字典或列表会被序列化为一行 JSON 字符串。例如：
```bash
echo '{"DB":{"HOST":"localhost","PORT":5432}}' | python3 json2env.py
# 输出：
# DB_HOST=localhost
# DB_PORT=5432
```

所以 JSON 里的嵌套字段 `{"a": {"b": 1}}` 在 .env 里变成 `a_b=1`。

### .env 里有注释怎么办？

注释（`#` 开头行）会被自动跳过。转换时只输出键值对，注释不保留到 JSON 中。

### .env 的引号会被保留吗？

双引号和单引号只作为值边界标记，不会出现在值里。
例如 `.env` 中 `NAME="Alice"` 转 JSON 后是 `{"NAME": "Alice"}`（值不带引号）。

### 支持哪些 .env 写法？

- `KEY=VALUE` — 基础键值对
- `KEY="quoted value"` — 带引号的值
- `KEY='single quoted'` — 单引号值
- `# comment` — 注释行（被忽略）
- 不支持 Shell 变量展开（`$VAR` 或 `${VAR}`）

### 布尔值和数字在转换时会有变化吗？

JSON 的 `true`/`false`/`null`/数字会被原样保留。
JSON → .env 时，`{"FLAG": true}` 会变成 `FLAG=True`。
.env → JSON 时，纯数字值会尝试解析为数字类型。

### 需要安装 Python 包吗？

零依赖。只需要 Python 3.6+ 标准库，`argparse` `json` `re` `sys` 都是内置模块。

### 能处理大型 JSON 文件吗？

可以。`json_to_env` 一次只输出一行，不把整个结果放在内存中格式化。
但 JSON 解析本身需要把整个结构加载到内存（Python `json.loads` 的限制），
如果你有几 GB 的超大 JSON，建议用流式 JSON 解析器预处理。

## 和同类工具的区别

| 工具 | 安装 | 方向 | 特点 |
|:-----|:-----|:-----|:-----|
| **json2env**（本工具） | 单文件，零依赖 | 双向 | 嵌套扁平化，注释跳过 |
| `python-dotenv` | `pip install python-dotenv` | .env 读取 | 侧重 Python 加载，不产出 JSON |
| `jq` + 管道 | `apt install jq` | JSON 处理 | 通用 JSON 处理，不专门处理 .env |
| 在线转换器 | 浏览器 | 双向 | 不能管道操作，有数据隐私风险 |

## 许可证

MIT
