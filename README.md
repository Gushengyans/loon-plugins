# Loon Plugins (iOS / iPadOS / macOS Universal)

跨端通用的 Loon 插件镜像仓库，自动同步上游并修正系统/版本号元数据限制，让 **iOS、iPadOS、macOS** 共用同一条订阅链接。

## Siri 大模型 (`Siri.LLM.lpx`)

- **上游来源**：[SirilLM/siri-llm](https://github.com/SirilLM/siri-llm)
- **通用订阅链接（iOS / iPadOS / macOS 通用）**：
  ```text
  https://raw.githubusercontent.com/Gushengyans/loon-plugins/main/Siri.LLM.lpx
  ```
- **仅做的兼容修正**：
  1. 将 `#!system=ios` 改为 `#!system=iOS, iPadOS, macOS`
  2. 移除 `#!loon_version=...`（避免 Loon for macOS `0.x` 版本号被 iOS `3.x` 版本校验拦截）
  3. 其余 `[Argument]`、`[Script]`（直指上游最新 JS）、`[MitM]` 与上游保持完全一致。

### 打开设置面板
- **iOS**：设置 → 千问 → 反馈与申诉
- **macOS**：系统设置 → Apple 智能与 Siri → 千问 → 反馈与申诉，或浏览器直接访问 `https://oauth2-open.qianwen.com/gateway/oauth/banned`（需开启 MITM 并信任 Loon 证书）
