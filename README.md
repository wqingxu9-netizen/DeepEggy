# DeepEggy · 配料表翻译官

包装上的「碳酸氢钠」，和家里的小苏打有什么关系？在 DeepEggy 首页搜「小苏打」，就能找到同一个词条，看看它在食品里起什么作用。遇到一整张配料表，也可以拍照或扫码，把包装文字核对好后逐项阅读。

![DeepEggy 本地运行首页，左侧是扫码、拍照和配料词典入口，右侧是示例和商品索引](shots/github-home.png)

## 第一次打开，从哪儿试起？

| 你手边有什么 | 从首页进入 | 可以看到什么 |
| --- | --- | --- |
| 一个陌生配料名 | **查配料词典** | 按名称或别名搜 208 个本地词条。试试「小苏打」「CMC」或「果胶」，展开看作用、别名与常见用途。 |
| 一张包装照片 | **拍配料表** | 照片和可编辑文字在同一个核对窗口里。识别有错可以改，识别不出也可以看图手填。 |
| 商品条码 | **扫条形码** | 查本地商品记录，必要时联网补全。拿到配料后，可以先核对口味、规格和文字，再发起解读。 |
| 想先看看结果长什么样 | **首页示例** | 打开演示卡，体验配料拆解、营养标签和分享卡片。示例使用预置数据。 |

词典与示例打开即用。真实商品的 AI 解读需要单独配置服务。

## 在电脑上运行

需要 **Python 3.10 或更高版本**。基础界面和词典使用 Python 标准库与原生 JavaScript，克隆后即可启动。

~~~sh
git clone https://github.com/wqingxu9-netizen/DeepEggy.git
cd DeepEggy
~~~

**Windows PowerShell**

~~~powershell
$env:HOST = "127.0.0.1"
$env:PORT = "8080"
python -m app.backend.main
~~~

**macOS 或 Linux**

~~~sh
HOST=127.0.0.1 PORT=8080 python3 -m app.backend.main
~~~

浏览器打开 [本机首页](http://127.0.0.1:8080/)。在启动服务的终端按 Ctrl+C 即可停止。

### 开启 AI 解读和照片识别

| 功能 | 配置 |
| --- | --- |
| AI 解读 | 给后端设置环境变量 DEEPSEEK_API_KEY，再启动服务。确认后的文字会送往配置的模型服务。 |
| 本地 OCR | 使用支持的 NVIDIA GPU，按 [PaddleOCR 安装脚本](setup_paddleocr.ps1) 配置独立环境。 |
| 云 OCR | 后端支持百度 OCR 或智谱视觉模型，凭据名称见[云识别适配器](app/backend/ocr_cloud.py)。启用云识别时，照片会发送到所配置的服务。 |

Windows 也可以把 [配置示例](scripts/env.local.example) 复制为同目录的 env.local，填入需要的凭据，再运行 [Windows 启动脚本](scripts/start_local.bat)。真实密钥只保存在本机。

## 配料的出处如何核对？

- **包装照片**显示在本次核对窗口。确认后，后端使用编辑后的文字分析。
- **Open Food Facts 商品记录**在配料结果中标明数据库名称，并提供商品原记录与数据许可链接。同一品牌的不同口味或批次可能使用不同配方，请和手中这件商品核对。[数据使用条款](https://world.openfoodfacts.org/data)
- **按商品名搜索**时，候选配料必须能在对应来源的摘要中逐字找到。取不到原文就提示手填，也可以回到首页拍包装。
- **模型解读**用于辅助阅读标签。核对过敏原时，请查看实物包装上的配料、致敏物质及交叉接触提示。

## 开发与验证

浏览器负责扫码、词典搜索和配料核对，Python 后端负责条码查询、OCR 调度和 AI 解读。

| 想了解的部分 | 入口 |
| --- | --- |
| 页面和词典 | [前端](app/frontend/) · [配料词典构建脚本](scripts/build_ingredient_glossary.py) |
| 扫码、识别与解读 | [后端入口](app/backend/main.py) · [条码与来源匹配](app/backend/barcode_lookup.py) · [接口说明](docs/后端接口说明.md) |
| 回归测试 | [测试目录](app/tests/)含条码图片、配料解析、逐字摘录与来源匹配用例。 |

在项目根目录执行以下命令。JavaScript 测试使用 Node.js，运行完整 Python 测试目录需要 pytest。

~~~sh
node app/tests/test_ingredient_glossary.js
node app/tests/test_barcode_images.js
python -m pytest app/tests
~~~

## 项目记录与许可

项目保留了开发过程、数据来源和第三方实现的核对记录。复用时，请分别查看代码、商品数据库和第三方组件各自的许可。

[六个参考项目与本次实现](docs/配料核对与来源.md) · [原创声明与 AI 使用说明](原创声明与AI使用说明.md) · [开发日志](docs/开发日志.md) · [赛期时间线与数据构建记录](docs/整理与时间线核查_2026-11-22.md)
