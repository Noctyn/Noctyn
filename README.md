<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
  <img alt="Noctyn" src="./assets/banner-dark.svg" width="100%" />
</picture>

<br/>
<br/>

<a href="https://blog.nairo.top"><img src="https://img.shields.io/badge/Blog-Velmira_%E7%9A%84%E5%8D%9A%E5%AE%A2-38bdf8?style=flat-square&logo=astro&logoColor=white" alt="Blog" /></a>
<a href="mailto:atrophy-lard-blob@duck.com"><img src="https://img.shields.io/badge/Email-atrophy--lard--blob%40duck.com-0ea5e9?style=flat-square&logo=duckduckgo&logoColor=white" alt="Email" /></a>
<a href="https://github.com/Noctyn/Bilibili-Evolved"><img src="https://img.shields.io/badge/Bilibili--Evolved-%E8%87%AA%E7%94%A8%E7%BB%84%E4%BB%B6%E5%88%86%E6%94%AF-fb7299?style=flat-square&logo=bilibili&logoColor=white" alt="Bilibili-Evolved" /></a>
<img src="https://img.shields.io/github/stars/Noctyn?affiliations=OWNER&style=flat-square&logo=github&color=818cf8" alt="GitHub Stars" />
<img src="https://img.shields.io/github/followers/Noctyn?style=flat-square&logo=github&color=6366f1" alt="GitHub Followers" />

</div>

---

### 关于我

主要在业余时间折腾一些改善日常体验的小工具，核心聚焦在三个方向：

- **浏览器体验增强**：面向 B 站、Gemini、X (Twitter)、YouTube、Discord、贴吧等站点的原生风格油猴脚本，偏好复用官方接口、零外部 API Key 与克制的原生 UI 融入。
- **漫画阅读与备份迁移**：围绕 **Mihon / Tachiyomi** 生态编写备份迁移工具与现代 Web 阅读前端，打通拷贝漫画、再漫画、动漫之家等数据源。
- **Cloudflare Workers 轻应用**：基于 Workers / Durable Objects 构建反向代理网关与个人轻量化自部署服务。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=ts,js,py,vue,astro,go,cloudflare,tailwind,vite,git&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=ts,js,py,vue,astro,go,cloudflare,tailwind,vite,git&theme=light" />
    <img alt="Tech Stack" src="https://skillicons.dev/icons?i=ts,js,py,vue,astro,go,cloudflare,tailwind,vite,git&theme=dark" />
  </picture>
</div>

---

### 精选代表作

<table>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/copy2mihon">copy2mihon</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/copy2mihon?style=flat-square&color=818cf8" alt="stars" /><br/>
      <sub>导出拷贝漫画 (CopyManga) 书架订阅与阅读历史至 Mihon / Tachiyomi 备份 (<code>.tachibk</code>)，支持双向智能合并与增量同步。</sub><br/><br/>
      <code>Python</code> · <code>Protobuf</code> · <code>Mihon</code>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/bilibili-comment-exporter">bilibili-comment-exporter</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/bilibili-comment-exporter?style=flat-square&color=38bdf8" alt="stars" /><br/>
      <sub>B 站视频与 UP 主空间全站评论区导出油猴脚本，支持主评论与楼中楼 CSV 导出及 IP 属地 / 等级数据看板。</sub><br/><br/>
      <code>JavaScript</code> · <code>Tampermonkey</code> · <a href="https://greasyfork.org/zh-CN/scripts/582735">Greasy Fork</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/gemini-inline-usage-tracker">gemini-inline-usage-tracker</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/gemini-inline-usage-tracker?style=flat-square&color=38bdf8" alt="stars" /><br/>
      <sub>优雅嵌入在 Google Gemini 输入框下方的原生风格额度使用监测条，实时统计 5 小时 / 每日配额与重置倒计时。</sub><br/><br/>
      <code>JavaScript</code> · <code>Tampermonkey</code> · <a href="https://greasyfork.org/scripts/603683-gemini-inline-usage-tracker">Greasy Fork</a>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/x-native-translator">x-native-translator</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/x-native-translator?style=flat-square&color=818cf8" alt="stars" /><br/>
      <sub>Twitter / X 原生翻译油猴脚本，直接复用当前会话调用 Grok AI / 原生翻译接口，支持悬停与自动双模式。</sub><br/><br/>
      <code>JavaScript</code> · <code>Tampermonkey</code> · <a href="https://greasyfork.org/zh-CN/scripts/602228">Greasy Fork</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/bili-ip">bili-ip</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/bili-ip?style=flat-square&color=38bdf8" alt="stars" /><br/>
      <sub>给 B 站网页版补全 IP 属地显示的油猴脚本，覆盖视频页、评论区、动态流、个人主页及悬浮名片。</sub><br/><br/>
      <code>JavaScript</code> · <code>Tampermonkey</code> · <a href="https://greasyfork.org/zh-CN/scripts/609741">Greasy Fork</a>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/Noctyn/CopyManga-Vue">CopyManga-Vue</a></b>
      <img align="right" src="https://img.shields.io/github/stars/Noctyn/CopyManga-Vue?style=flat-square&color=818cf8" alt="stars" /><br/>
      <sub>基于 Vue 3、Tailwind CSS v4 与 Cloudflare Workers 构建的拷贝漫画现代无广告单页 Web 阅读端。</sub><br/><br/>
      <code>Vue 3</code> · <code>TypeScript</code> · <code>Workers</code>
    </td>
  </tr>
</table>

---

### 完整项目目录

#### 1. B 站生态脚本

> 以下 4 个脚本也均已同步移植为原生组件并集成在自用分支 **[Noctyn/Bilibili-Evolved](https://github.com/Noctyn/Bilibili-Evolved)** 中，安装 Bilibili-Evolved 的用户可直接通过组件直链导入。

| 项目 | 简介 | 技术栈 | 安装 / 链接 |
| :--- | :--- | :--- | :--- |
| [bilibili-comment-exporter](https://github.com/Noctyn/bilibili-comment-exporter) | B 站视频 / UP 主空间评论区导出油猴脚本（含楼中楼与统计看板） | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/582735) |
| [bili-ip](https://github.com/Noctyn/bili-ip) | 给 B 站网页版补全 IP 属地显示（视频、评论、动态、主页、名片） | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609741) |
| [bili-trans](https://github.com/Noctyn/bili-trans) | 给 B 站网页版评论区及楼中楼添加手机 APP 原生 gRPC 翻译功能 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609781) |
| [bilibili-auto-dark](https://github.com/Noctyn/bilibili-auto-dark) | B 站网页版夜间模式跟随系统自动切换 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609786) |

#### 2. 漫画 / Mihon 生态

| 项目 | 简介 | 技术栈 | 状态 |
| :--- | :--- | :--- | :--- |
| [copy2mihon](https://github.com/Noctyn/copy2mihon) | 拷贝漫画书架与阅读历史导出至 Mihon / Tachiyomi 备份（支持双向合并） | Python | Active |
| [copy2mihon-script](https://github.com/Noctyn/copy2mihon-script) | 在浏览器中将拷贝漫画书架与历史直接导出为 Mihon 备份的油猴脚本 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609782) |
| [zai2mihon](https://github.com/Noctyn/zai2mihon) | 将再漫画 (ZaiManhua) 书架订阅与阅读历史导出为 Mihon 备份 | Python | Active |
| [CopyManga-Vue](https://github.com/Noctyn/CopyManga-Vue) | Vue 3 + Cloudflare Workers 构建的拷贝漫画现代 Web 客户端 | Vue / TypeScript | Active |
| [dmzj2mihon](https://github.com/Noctyn/dmzj2mihon) | 动漫之家 (dmzj) 订阅数据备份并导入至 Mihon / Tachiyomi | Python | Archived |

#### 3. 跨站油猴脚本

| 项目 | 简介 | 技术栈 | 安装 / 链接 |
| :--- | :--- | :--- | :--- |
| [gemini-inline-usage-tracker](https://github.com/Noctyn/gemini-inline-usage-tracker) | 嵌入在 Google Gemini 输入框下方的原生风格额度使用监测条 | JavaScript | [Greasy Fork](https://greasyfork.org/scripts/603683-gemini-inline-usage-tracker) |
| [x-native-translator](https://github.com/Noctyn/x-native-translator) | X (Twitter) 悬停 / 自动 Grok AI 原生翻译油猴脚本 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/602228) |
| [x-location](https://github.com/Noctyn/x-location) | X (Twitter) 账号归属地标注与异常提示油猴脚本 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/602309) |
| [yt-native-translator](https://github.com/Noctyn/yt-native-translator) | YouTube 评论区原生翻译（免 API Key） | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/602312) |
| [discord-chat-translator](https://github.com/Noctyn/discord-chat-translator) | Discord 网页端聊天消息增强翻译（悬停 / 视口批量翻译） | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/602535) |
| [tieba-archiver-userscript](https://github.com/Noctyn/tieba-archiver-userscript) | 百度贴吧帖子存档油猴脚本（客户端 Protobuf 接口抓取与 JSON 导出） | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609783) |
| [youtube-oops-account-switcher](https://github.com/Noctyn/youtube-oops-account-switcher) | YouTube `/oops` 限制页 Google 账号快速切换助手 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609784) |
| [agy-dark](https://github.com/Noctyn/agy-dark) | Google Antigravity 认证页原生级夜间模式油猴脚本 | JavaScript | [Greasy Fork](https://greasyfork.org/zh-CN/scripts/609785) |

#### 4. 工具 & Cloudflare Workers

| 项目 | 简介 | 技术栈 |
| :--- | :--- | :--- |
| [claude2qwen](https://github.com/Noctyn/claude2qwen) | 将 Claude 导出的聊天记录转换为 Qwen Studio 兼容导入格式 | Python |
| [pixiv-proxy](https://github.com/Noctyn/pixiv-proxy) | 基于 Cloudflare Workers 的全功能 Pixiv API、OAuth 鉴权与图片 CDN 反向代理网关 | JavaScript |

---

<div align="center">
  <sub>更多文章与随笔记录在 <a href="https://blog.nairo.top">Velmira 的博客</a> · 联系邮箱 <a href="mailto:atrophy-lard-blob@duck.com">atrophy-lard-blob@duck.com</a></sub>
</div>
