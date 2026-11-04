<p align="center">
  <img src="./assets/readme/hero.png" width="100%" alt="N-Gallery：文件夹即相册，以真实风景与猫咪照片组成的瀑布流拼贴">
</p>

<p align="center">
  <strong>为个人照片与作品集准备的轻量相册：文件夹即相册。</strong><br>
  将图片放入 public/albums，自动生成相册列表，以响应式瀑布流浏览并打开大图。
</p>

<p align="center">
  <a href="https://github.com/HP-Patience/gallery/stargazers"><img src="https://img.shields.io/github/stars/HP-Patience/gallery?style=flat-square&amp;color=9cc8e7" alt="GitHub stars"></a>
  <a href="https://github.com/HP-Patience/gallery/commits"><img src="https://img.shields.io/github/last-commit/HP-Patience/gallery?style=flat-square&amp;color=9cc8e7" alt="最近提交"></a>
  <a href="./package.json"><img src="https://img.shields.io/badge/Next.js-14.0.0-9cc8e7?style=flat-square" alt="Next.js 14.0.0"></a>
  <a href="./package.json"><img src="https://img.shields.io/badge/React-18-9cc8e7?style=flat-square" alt="React 18"></a>
</p>

## 看看相册

![N-Gallery 原 README 提供的界面截图](https://github.com/user-attachments/assets/770e53d0-c6a8-4be4-83bb-c73ac06f35b8)

上图沿用原 README 的界面截图；顶部封面使用本仓库的真实图片重新排版，不是运行截图。
原 README 提供的[在线演示](https://img.2am.top)也保留供参考，其内容及可用性不代表当前分支。

## 从文件夹到相册

不需要数据库，也没有上传管理后台。相册内容直接来自 `public/albums/` 下的一级子文件夹：文件夹名称就是相册名称。

```text
public/albums/
├── 旅行/
│   ├── mountain.jpg
│   └── evening.webp
└── 日常/
    └── cat.png
```

把图片放进对应目录，启动应用后访问 `/albums` 即可浏览；首页 `/` 会汇集各相册中的图片并随机排列。

- **瀑布流浏览**：根据屏幕宽度切换 1–4 列；卡片使用随机高度并裁切填充。
- **相册自动发现**：读取一级子文件夹，显示图片数量，并使用读取结果中的首张图片作封面。
- **大图查看**：点击图片打开查看器；支持左右方向键切换、`Esc` 关闭。
- **明暗主题**：通过导航栏按钮切换浅色与深色外观。
- **常见图片格式**：支持 `.jpg`、`.jpeg`、`.png`、`.gif`、`.webp`，扩展名不区分大小写。

## 本地运行

需要可运行 Next.js 14 的 Node.js 环境与 npm。仓库未锁定 Node.js 版本。

```bash
git clone https://github.com/HP-Patience/gallery.git
cd gallery
npm ci
npm run dev
```

打开 [http://localhost:3000](http://localhost:3000)。已有本地副本时，直接在仓库根目录执行后两条命令。

图片请放在相册文件夹内，而不是直接放在 `public/albums/` 根目录。当前扫描不递归读取更深层文件夹。

## 构建与部署

```bash
npm run build
npm start
```

部署时需保留 `public/albums/`，并提供能执行 Next.js API 路由、读取本地文件系统的服务端运行环境。**这不是仅上传静态文件即可运行的相册。**

`npm run build` 会在 Next.js 构建后执行 `fix.js`，为 `.next` 中名称含方括号的文件创建 URL 编码副本；这是仓库已有的 CDN 兼容处理，不替代服务端运行环境。

### 使用边界

- **图片默认公开**：`public/` 内的图片可通过 URL 直接访问；没有登录或相册访问权限控制，请勿放入私密照片。
- **图片需自行优化**：当前配置为 `images.unoptimized: true`，不启用 Next.js 自动图片优化。建议上传前自行压缩、缩放图片。
- **目录管理代替上传后台**：添加或删除图片需操作文件系统。托管环境若不支持持久化目录更新，需要重新部署；新增公共文件的可用性以部署平台为准。
- **发布前检查图片授权**：仓库包含示例图片；代码许可不等于图片的使用授权。

## 项目导航

```text
gallery/
├── public/albums/          # 图片内容：一级文件夹对应一个相册
├── components/
│   ├── Layout.tsx         # 导航、主题切换与页面布局
│   ├── MasonryGrid.tsx    # 瀑布流和大图查看入口
│   └── ImageViewer.tsx    # 大图查看器
├── pages/
│   ├── index.tsx          # 随机图片首页
│   ├── albums.tsx         # 相册列表
│   ├── album/[id].tsx     # 单个相册
│   ├── about.tsx          # 关于页面
│   └── api/               # 读取本地相册与图片
├── styles/globals.css     # 全局样式
└── next.config.js         # Next.js 配置
```

技术栈：**Next.js 14 · React 18 · TypeScript · Tailwind CSS**。
页面名称、导航及博客链接可在 `components/Layout.tsx` 中调整；关于内容见 `pages/about.tsx`。

更详细的历史操作说明见 [N-Gallery 使用说明](./N-Gallery使用说明.md)，涉及行为与配置时以当前代码为准。

## 来源与许可

原 README 使用 **N-Gallery** 名称，并指向 [forever218/N-Gallery](https://github.com/forever218/N-Gallery)；此处保留来源线索。

原 README 标注代码许可为 MIT，但当前仓库未附独立 `LICENSE` 文件。对外分发前，请核实并补齐适用的许可文本；图片授权需单独确认。
